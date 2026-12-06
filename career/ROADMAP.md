# From AI Outcomes Manager to AI Engineer / FDE

A 12-week plan to build, and be able to prove, the skills that Forward Deployed Engineer (FDE) and
applied AI engineering roles at Anthropic and OpenAI ask for.

## 1. What the roles ask for (from 2026 postings)

| Requirement in postings | Where you stand today | Gap to close |
|---|---|---|
| Building **production LLM apps** inside customer systems: prompt engineering, agents, **evaluation frameworks**, deployment at scale | You see deployments from the outcomes side | Ship code that calls models, is evaluated, and runs for real users |
| **Python** as the main language, plus TypeScript or another language | Unknown, so plan for a ramp-up | Write Python daily; add TypeScript for one MCP server |
| Technical artifacts: **MCP servers, sub-agents, agent skills** (Anthropic) | You have now read the best skills repo | Build one of each |
| About 4–7 years in a **technical, customer-facing** role, or engineering with consulting work | **Strong.** You work with enterprise AI customers every day | Show it with technical depth, not account management |
| Turning field work into **repeatable patterns** for Product and Engineering | **Strong.** Outcomes work is pattern-finding | Write it up publicly |
| High agency when things are ambiguous; judgment on evals, privacy, security and reliability | Partly there | Show it in project write-ups |

**Your edge.** Most engineering candidates have never sat across from an enterprise sponsor asking "was
this worth it?". You have. FDE is the role where that matters most. The story to tell is: *"I measured
whether AI deployments create value, then learned to build the systems myself."*

**Be honest about the gap.** These are engineering roles with coding interviews. A portfolio only helps
if you wrote it and can explain every line. Use Claude as a tutor and pair programmer, not a
ghostwriter. Interviewers will ask "why did you do it this way?", and that is where copied work shows.

## 2. The plan: four projects, each a portfolio piece

Each project produces a public repo, a short write-up with results, and a 2-minute demo you can talk
through in an interview.

### Weeks 1–3: Evals for the outcomes-review skill (`projects/outcomes-review-evals/`)
*Shows: evaluation frameworks, prompt engineering, Python, the Claude API.*
- Get the starter harness running, then do the exercises in its README yourself.
- Result to publish: "With the skill, outcome reviews passed X/Y checks vs. Z/Y without it, at $N per
  review." Include a chart and what you changed between versions.
- Learn: the Messages API, structured outputs, LLM-as-judge, rubric design, variance across runs, and
  cost per task.

### Weeks 4–6: An MCP server for a tool customers use
*Shows: MCP (named in Anthropic FDE postings), TypeScript, API integration, tool design.*
- Use `skills/mcp-builder` as your guide. Pick a system with a public API that enterprise customers rely
  on (for example a ticketing tool or a CRM sandbox).
- Write it in TypeScript to cover the second-language requirement.
- Write evals for it too: 10 realistic questions and whether the model answers them correctly with your
  tools (mcp-builder has an evaluation guide).

### Weeks 7–9: An agent that does a real deployment task end to end
*Shows: agent development, tool use, context management, reliability.*
- Example: an "adoption analyst" agent. It takes a usage export, finds low-adoption teams, explains
  likely causes, and drafts the outcomes review using your skill.
- Read `shared/agent-design.md` in the claude-api skill first. Decide where the agent loop runs (your
  own code vs. Managed Agents) and write down why. That trade-off is a likely interview question.
- Add guardrails: what it must not do, how errors are surfaced, and a cost budget.

### Weeks 10–12: Deploy, write up, and prepare
- Deploy one project so someone else can use it, for example a small web UI or a hosted MCP server.
- Write one technical blog post on what you learned evaluating AI outcomes, with real numbers from your
  projects.
- Interview prep (section 4).

## 3. Weekly rhythm (about 8–10 hours a week)

| Time | Activity |
|---|---|
| 3–4 h | Build on the current project. Type the code yourself; ask Claude to review it, not to write it. |
| 2 h | Python and data-structure practice (one or two problems a session) |
| 1–2 h | Read: Anthropic's engineering blog, API docs, one skill from this repo |
| 1 h | Write: update the project README with what you learned and what broke |
| 30 min | Rehearse one project story out loud |

## 4. Interview preparation

FDE loops usually test four things. Prepare for each:

1. **Coding (Python).** Practical problems such as parsing data, calling an API, or handling errors, not
   only puzzles. Practice timed.
2. **LLM system design.** "A bank wants Claude to answer analyst questions over 10M documents. Design
   it." Cover retrieval, evals, latency, cost, security and how you'd roll it out. Your projects give
   you real numbers to cite.
3. **Customer scenario.** "The customer's pilot is failing and the VP is unhappy. What do you do?" This
   is your strongest area. Answer with a technical diagnosis plan, not only stakeholder management.
4. **Your projects in depth.** Expect "why this design?", "what didn't work?" and "how did you know it
   was better?". Evals give you the answer to the last one.

Story bank to prepare (STAR format: situation, task, action, result):
- A deployment at work where you found why adoption stalled and what changed after
- A time you turned field feedback into a product change
- Each of the four projects: the problem, the hardest bug, and the measured result

## 5. Checkpoints

- **Week 3:** the eval harness runs with your own changes, and you can explain every function.
- **Week 6:** the MCP server works in Claude and has evals.
- **Week 9:** the agent completes the task on 3 real-shaped datasets.
- **Week 12:** two public write-ups, one deployed project, and applications sent.

## Sources
- Anthropic FDE postings: [anthropic.com/careers](https://www.anthropic.com/careers/jobs/4985877008),
  [Applied AI FDE](https://builtin.com/job/forward-deployed-engineer/7698230),
  [Custom Agents FDE](https://jobs.generalcatalyst.com/companies/anthropic/jobs/69414582-forward-deployed-engineer-custom-agents)
- OpenAI FDE postings: [FDE SF](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/),
  [FDE Healthcare](https://openai.com/careers/forward-deployed-engineer-(fde)-healthcare-sf-san-francisco/),
  [FDSE SF](https://openai.com/careers/forward-deployed-software-engineer-sf/)

Requirements change; reread the current postings before applying.
