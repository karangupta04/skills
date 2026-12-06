# Project 1: Does the outcomes-review skill actually help?

This harness gives the model three realistic requests, once **with** the `ai-outcomes-review` skill
and once **without** it (the baseline), then grades every answer two ways:

- **Code graders** (`graders.py`): rule checks such as "does the summary have Goal/Result/Adoption/Ask
  lines?" and "is time saved given as a range?". They're cheap, fast and repeatable.
- **An LLM judge** (`judge()` in `run_eval.py`): scores what rules can't see, such as whether the review
  ties usage to the customer's goal. It returns structured JSON, validated by a Pydantic model.

The three cases cover a normal QBR, a messy renewal with no success criteria, and an out-of-scope
request where the skill should *not* produce a review (this tests its "when not to use" section).

## Run it

```bash
pip install -r requirements.txt
ant auth login        # or set ANTHROPIC_API_KEY
python run_eval.py --dry-run     # tests the graders on fixtures/, no API calls, free
python run_eval.py --runs 1      # 6 generations + 4 judge calls; check the printed cost
python run_eval.py --runs 3      # once it works: 3 runs per case to see variance
```

If Claude Code warns that its own `/login` is expiring, run `/login` before going on, or it can switch
to this sign-in without asking and bill the Console organization.

The generation calls opt into **server-side fallbacks** (`fallbacks="default"`): if the model declines a
request, the API retries on a fallback model in the same call. Remove those two lines if you'd rather a
declined request simply stop.

## Exercises (do these yourself; this is the learning)

Work in order. After each, write two or three sentences in `NOTES.md`: what you changed, what the
numbers did, and why you think so. Those notes become your write-up and your interview answers.

1. **Read every line.** Explain to someone (or to Claude, as a quiz) what `load_skill`, `generate`,
   `grade` and `judge` do, and why the judge writes its reasoning *before* its scores.
2. **Break a grader.** `time_saved_is_range` uses a regex. Write three outputs that should pass but fail,
   or the reverse. Fix it. This is the most common real eval bug: the grader, not the model, is wrong.
3. **Add 5 cases** from your real work, anonymized: different industries, a hostile sponsor, missing
   data. More, better cases matter more than any other change.
4. **Measure variance.** Run `--runs 5`. Does the skill's advantage hold across runs, or is it noise?
   Report mean and spread, not one number.
5. **Check the judge.** Grade 10 outputs yourself, blind. How often do you agree with the judge? If it's
   under ~80%, rewrite the rubric. Never trust a judge you haven't checked.
6. **Sweep effort.** Try `low`, `medium` and `high`. Plot pass rate against cost per review. Which would
   you ship to a customer, and why?
7. **Improve the skill**, not the grader, to fix the weakest check. Re-run. Did anything else get worse?
8. **Write it up**: a README section with a results table, a chart, and three things you learned.

## What this shows an interviewer

Evaluation frameworks, prompt engineering, structured outputs, cost and quality trade-offs, and the
judgment to question your own measurements. Those are exactly what FDE postings list.
