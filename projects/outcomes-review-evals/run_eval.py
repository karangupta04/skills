"""Compare model output with and without the ai-outcomes-review skill.

Usage:
  python run_eval.py --dry-run          # test the graders on a saved output, no API calls
  python run_eval.py --runs 3           # real run: 3 cases x 2 conditions x 3 runs
"""
import argparse
import json
import statistics
from pathlib import Path

from pydantic import BaseModel

from graders import GRADERS

HERE = Path(__file__).parent
SKILL_DIR = HERE.parents[1] / "skills" / "ai-outcomes-review"
MODEL = "claude-opus-5-5"
JUDGE_MODEL = "claude-opus-5-5"
PRICE_PER_MTOK = {"input": 4.00, "output": 20.00}  # Claude Opus 5.5, USD


def load_skill() -> str:
    """Give the model the skill the way a harness would: SKILL.md plus its references."""
    parts = [(SKILL_DIR / "SKILL.md").read_text()]
    for ref in sorted((SKILL_DIR / "references").glob("*.md")):
        parts.append(f"\n\n# File: references/{ref.name}\n\n{ref.read_text()}")
    return "".join(parts)


def generate(client, prompt: str, system: str | None) -> tuple[str, float]:
    kwargs = {"system": system} if system else {}
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        output_config={"effort": "medium"},  # Exercise: sweep low/medium/high
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",  # if a request is declined, the API retries on a fallback model
        messages=[{"role": "user", "content": prompt}],
        **kwargs,
    )
    if response.stop_reason == "refusal":
        return "[REFUSED]", 0.0
    text = "\n".join(b.text for b in response.content if b.type == "text")
    u = response.usage
    cost = (u.input_tokens * PRICE_PER_MTOK["input"] + u.output_tokens * PRICE_PER_MTOK["output"]) / 1e6
    return text, cost


class JudgeVerdict(BaseModel):
    reasoning: str
    tied_to_business_goal: int  # 1-5
    honest_value_estimate: int  # 1-5
    clear_ask: int              # 1-5


JUDGE_PROMPT = """You are grading a draft customer outcomes review for an enterprise AI deployment.
Score each criterion from 1 (poor) to 5 (excellent). Write your reasoning first.

- tied_to_business_goal: does it connect usage to the customer's stated goal, not just activity counts?
- honest_value_estimate: are value claims traceable, conservative, and labelled as estimates where needed?
- clear_ask: does it end with one specific decision or action for the reader?

<user_request>
{prompt}
</user_request>

<draft>
{output}
</draft>"""


def judge(client, prompt: str, output: str) -> JudgeVerdict:
    response = client.messages.parse(
        model=JUDGE_MODEL,
        max_tokens=4000,
        messages=[{"role": "user", "content": JUDGE_PROMPT.format(prompt=prompt, output=output)}],
        output_format=JudgeVerdict,
    )
    return response.parsed_output


def grade(case: dict, output: str) -> dict:
    results = {name: GRADERS[name](output) for name in case["checks"]}
    return {"checks": {k: {"pass": v[0], "note": v[1]} for k, v in results.items()},
            "pass_rate": sum(v[0] for v in results.values()) / len(results)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-judge", action="store_true")
    args = parser.parse_args()

    cases = json.loads((HERE / "cases.json").read_text())

    if args.dry_run:
        sample = (HERE / "fixtures" / "sample_output.md").read_text()
        print(json.dumps(grade(cases[0], sample), indent=2))
        return

    import anthropic
    client = anthropic.Anthropic()
    skill = load_skill()
    rows = []
    for case in cases:
        for condition, system in [("with_skill", skill), ("baseline", None)]:
            for run in range(args.runs):
                output, cost = generate(client, case["prompt"], system)
                row = {"case": case["id"], "condition": condition, "run": run, "cost_usd": cost,
                       **grade(case, output), "output": output}
                if not args.no_judge and "no_unrequested_review" not in case["checks"]:
                    row["judge"] = judge(client, case["prompt"], output).model_dump()
                rows.append(row)
                print(f"{case['id']:28} {condition:10} run {run}: pass_rate {row['pass_rate']:.2f}  ${cost:.3f}")

    out = HERE / "results.json"
    out.write_text(json.dumps(rows, indent=2))
    print(f"\nSaved {len(rows)} rows to {out}\n")
    for condition in ["with_skill", "baseline"]:
        sub = [r for r in rows if r["condition"] == condition]
        print(f"{condition:10} mean check pass rate {statistics.mean(r['pass_rate'] for r in sub):.2f}"
              f"   mean cost ${statistics.mean(r['cost_usd'] for r in sub):.3f}")


if __name__ == "__main__":
    main()
