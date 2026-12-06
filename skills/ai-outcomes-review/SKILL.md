---
name: ai-outcomes-review
description: >
  Turn AI product usage data, customer notes and stakeholder input into an
  outcomes review that shows the business value an enterprise customer got from
  an AI deployment. Use this whenever the user mentions a QBR, EBR, business
  review, value realization, ROI or time-saved analysis, adoption metrics,
  renewal or expansion prep, a customer health summary, or "what impact has this
  customer seen", even if they don't say "outcomes review". Also use it when
  they paste usage exports (active users, queries, agent runs, assistant
  sessions) and ask what the numbers mean for the customer.
---

# AI outcomes review

An outcomes review answers one question for an executive sponsor: *is this AI
deployment changing how our people work, and is it worth more investment?*
Activity numbers alone don't answer it. The review's job is to connect usage to
a business result that the sponsor already cares about.

## When not to use this

- **Debugging a single metric or data pipeline.** Just answer the question.
- **An internal forecast or pipeline note** where the reader is your own team,
  not the customer. Use a plain status update instead.
- **The user only wants the numbers reformatted** into a table or chart. Do that
  and stop. Don't add a narrative they didn't ask for.

## Workflow

### Stage 1: Gather context

Find out, from the user or from connected tools (CRM, docs, chat, email):

1. The customer, the reader (title and what they're measured on) and the meeting
   (QBR, renewal, expansion pitch).
2. The **success criteria agreed at kickoff**. These anchor the whole review. If
   no one wrote them down, say so; that is a finding in itself.
3. Usage data for the period, plus the period before it for comparison.
4. Two or three concrete stories: a team, a workflow, and what changed.

Exit when you can say in one sentence what result the sponsor bought the product
for. If you can't, ask. Don't guess, because a review built around the wrong goal
is worse than no review.

### Stage 2: Build the value chain

For each success criterion, connect **usage → behavior change → business
result**. Read `references/metrics.md` to choose metrics and to estimate time
saved honestly.

Avoid these common failure modes. Each one makes a sponsor trust the deck less:

- **Vanity totals.** "1.2M queries" means nothing without the number of users and
  the trend. Prefer rates: weekly active / licensed seats, queries per active user.
- **Inflated time saved.** Multiplying every query by 5 minutes invents a number
  that finance will reject. Use the conservative method in the reference file and
  show your assumption.
- **Averages that hide the story.** One department at 80% adoption and five at 10%
  is a different conversation from "35% overall". Break it down.
- **No "so what".** Every chart needs one sentence saying what it means for the
  reader.

### Stage 3: Write it

Use the structure in `references/review-template.md`. The executive summary has a
fixed format, because sponsors often read only that part. The rest can flex to
fit the meeting.

Put risks and low-adoption areas in the review alongside a plan to fix them.
Sponsors usually know already; hiding them costs credibility at renewal.

### Stage 4: Reader test

Before handing it over, read the executive summary as the sponsor would: with no
context, in 60 seconds. If a subagent is available, give it only the summary and
ask: "What did this customer get, and what is being asked of you?" If it can't
answer both, rewrite the summary.
