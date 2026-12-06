# Metrics for AI outcomes reviews

## Contents
1. Adoption
2. Engagement depth
3. Time saved (conservative method)
4. Business outcomes by function

## 1. Adoption
| Metric | Why it matters |
|---|---|
| Weekly active users / licensed seats | The main health signal. Trend over 8–12 weeks matters more than one week. |
| Activation: % of provisioned users with ≥1 meaningful action in first 30 days | Shows if rollout and enablement worked. |
| Adoption by department or role | Finds both the champions and the gaps. |

## 2. Engagement depth
| Metric | Why it matters |
|---|---|
| Actions per active user per week | Separates habit from curiosity. |
| Retention: % of month-1 users still active in month 3 | Shows if the product stayed useful after the novelty. |
| Share of usage in high-value workflows (agents, assistant tasks, not just lookups) | Indicates maturity of use. |
| Positive feedback rate (thumbs up / total rated) | Proxy for answer quality. |

## 3. Time saved (conservative method)
Finance teams discount numbers they can't trace. Build the estimate so each step
can be challenged on its own:

1. Count **completed tasks** (a resolved search, an answered question, a finished
   agent run), not raw queries.
2. Assign **minutes saved per task by task type**, taken from a customer survey or
   a timed sample. If you have no data, use a low assumption and label it as one.
3. Apply a **realization factor** (often 0.3–0.5): not every minute saved becomes
   productive work.
4. Report hours, then cost, and show the formula:
   `tasks × minutes saved × realization ÷ 60 × loaded hourly cost`.

Always give a range (low and high assumption), not a single number.

## 4. Business outcomes by function
| Function | Outcome to connect to |
|---|---|
| Support | Ticket deflection, time to resolution, new-agent ramp time |
| Engineering | Time to find answers or code, onboarding time, incident resolution time |
| Sales | Ramp time, time spent on RFPs and account research |
| HR / IT | Ticket volume on repeated questions |

Use the customer's own figures where possible. A number the customer reported is
worth more than a larger one you estimated.
