# What the best skills in this repo teach

These are notes from reading the 19 skills in `skills/`. The goal was to find the
patterns that make a skill work well, so we can reuse them in our own skills.

## The five skills most worth studying

| Skill | Why it's worth reading |
|---|---|
| `skill-creator` | The method for building skills: interview, draft, test against a baseline, grade, rewrite, then tune the description. |
| `discernment-nudge` | The best example of precise boundaries. Most of the file says when *not* to act. |
| `frontend-design` | Fights the model's own defaults by naming the generic outputs ("tells") it should avoid. |
| `internal-comms` | A short router: SKILL.md picks a format, and each format lives in its own file under `examples/`. |
| `doc-coauthoring` | A staged workflow with an exit condition for each stage, ending with a "reader test" by a fresh Claude that has no context. |

The Office skills (`docx`, `pptx`, `xlsx`, `pdf`) are worth reading for a different reason. They are production
skills, and they show how to push fragile, repeated work into scripts (`scripts/validate.py`, `soffice.py`)
instead of prose.

## Ten patterns to reuse

### 1. The description decides whether the skill runs
Only `name` and `description` are always in context. Everything about *when to trigger* goes in the
description, not the body. `skill-creator` says Claude tends to under-trigger skills, so descriptions should
be a bit "pushy": list concrete phrases, file types and situations. `claude-api` takes this further with
explicit `TRIGGER` and `SKIP` clauses.

### 2. Progressive disclosure: three loading levels
1. Metadata (~100 words), always loaded.
2. SKILL.md body, loaded when the skill triggers. Keep it under about 500 lines.
3. `references/`, `scripts/` and `assets/`, loaded or run only when needed.

`internal-comms` is the smallest example: a 32-line SKILL.md that routes to one of four example files.
`claude-api` is the largest: one folder per language, and Claude reads only the folder it needs.

### 3. Say when *not* to act, and say it in detail
`discernment-nudge` spends more words on its exclusions than on its main behavior: creative writing, code
the user will run, "the user already asked you to verify", "the user gave you the material". Good boundaries
stop a skill from becoming noise.

### 4. Explain why instead of shouting MUST
`skill-creator`: "explain to the model why things are important in lieu of heavy-handed musty MUSTs." When
the model knows the reason, it handles edge cases that the rules don't cover.

### 5. Name the default you want to avoid
`frontend-design` lists the looks AI-generated design falls into (cream background with a terracotta accent,
the "SaaS card kit", ALL-CAPS eyebrow labels). Naming the failure mode works better than asking for
something "distinctive".

### 6. Fix the output format exactly where it matters
The 3P update format in `internal-comms` is strict: one emoji line plus Progress, Plans and Problems, one to
three sentences each. `discernment-nudge` fixes its exact lead-in line. Use a strict format where people
skim, and leave the rest flexible.

### 7. Give stages exit conditions
`doc-coauthoring`: context gathering is done when you "can ask about edge cases and trade-offs without
needing basics explained." A clear exit test is better than "ask some questions".

### 8. Plan, critique the plan, then build
`frontend-design` makes the model write a short plan, compare it with what it would produce for *any*
similar prompt, and revise the generic parts before writing code.

### 9. Test with a reader who has no context
`doc-coauthoring` has a fresh subagent read the draft and checks whether it understood it. This is cheap and
catches missing context before a real reader does.

### 10. Measure the skill, don't just feel it
`skill-creator` runs each test prompt twice, with and without the skill, then grades both against
assertions (`agents/grader.md`, `scripts/aggregate_benchmark.py`) and tunes the description with
`scripts/improve_description.py`.

## Applied: `skills/ai-outcomes-review`

As a worked example, `skills/ai-outcomes-review/` applies these patterns to work an AI Outcomes Manager does
often: turning usage data and customer notes into an outcomes review. It uses a pushy description (1),
a router SKILL.md with references (2), explicit "when not to" cases (3), reasons instead of MUSTs (4), named
failure modes such as vanity metrics (5), a strict executive summary format (6), stage exit conditions (7),
and a reader test before sending (9).

Next step: run it through `skill-creator` with three or four real prompts (pattern 10) and compare results
with and without the skill.
