# Evaluating AI Agents (DeepLearning.AI × Arize): learning workspace

My notes, labs and experiments for the short course **Evaluating AI Agents** from DeepLearning.AI and Arize AI.

> The lesson list below was written from memory and the course page couldn't be checked. Fix the titles to match the course as you go.

## Setup

```bash
cd learning/evaluating-ai-agents
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then add your keys
jupyter lab
```

The course notebooks are hosted on the DeepLearning.AI platform. Download them into `labs/` (one folder per lab) so you can run them locally and change them.

## Lesson tracker

| # | Lesson | Type | Done | Notes |
|---|--------|------|------|-------|
| 1 | Evaluation in the time of LLMs | Video | [ ] | [notes](notes/01-evaluation-basics.md) |
| 2 | Decomposing agents | Video | [ ] | |
| 3 | Lab 1: Building your agent | Lab | [ ] | |
| 4 | Tracing agents | Video | [ ] | |
| 5 | Lab 2: Tracing your agent | Lab | [ ] | |
| 6 | Adding router and skill evaluations | Video | [ ] | |
| 7 | Lab 3: Adding router and skill evaluations | Lab | [ ] | |
| 8 | Adding trajectory evaluations | Video | [ ] | |
| 9 | Lab 4: Adding trajectory evaluations | Lab | [ ] | |
| 10 | Adding structure to your evaluations (experiments) | Video | [ ] | |
| 11 | Lab 5: Adding structure to your evaluations | Lab | [ ] | |
| 12 | Improving your LLM-as-a-judge | Video | [ ] | |
| 13 | Monitoring agents | Video | [ ] | |

## Core concepts cheat sheet

- **Agent parts:** a *router* chooses what to do next, *skills/tools* do the work, and *memory/state* carries context between steps. Each part can fail on its own, so evaluate each one.
- **Tracing:** record every LLM call, tool call and span (OpenTelemetry / OpenInference) so you can see what the agent actually did. Arize Phoenix is the viewer.
- **Evaluator types:**
  - *Code-based*: deterministic checks (regex, JSON validity, does the SQL run, exact match).
  - *LLM-as-a-judge*: a model grades output against a rubric. Check it against human labels before you trust it.
  - *Human labels*: the ground truth used to calibrate the other two.
- **Router evals:** did it pick the right tool, and did it pass the right parameters?
- **Skill evals:** is each tool's output correct and relevant?
- **Trajectory / convergence:** does the agent take the expected path, and how efficiently? One measure is the share of runs that converge on the optimal number of steps.
- **Experiments:** a fixed dataset, a task and evaluators, run again after every prompt or model change to catch regressions.
- **Monitoring:** run the same evaluators on production traces and watch for drift.

## Layout

```
notes/   one markdown file per lesson (copy notes/_template.md)
labs/    course notebooks plus my own changes
```

## Glean tie-in ideas

- Apply router evals to a Glean agent's tool and action choices.
- Build a small golden dataset of real enterprise questions for experiments.
- Calibrate an LLM judge for answer groundedness against citations.
