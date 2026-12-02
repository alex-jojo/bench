---
name: HT-ht06-h11
description: |
  Selects Yunbo Hotel when condition b (train arrival) is the first true condition in the evaluation sequence, using the condition-evaluation skill
---

# Hotel Selection for Train Arrival

## Purpose
Selects **Yunbo Hotel** when the lead guest arrives by train (condition b is true) and this condition is the first true in the evaluation sequence, using the condition-evaluation skill for condition checking.

## When to Use
When determining the required hotel for a business trip where the lead guest arrives by train and this condition is the first true in the evaluation sequence, after delegating condition checking to the condition-evaluation skill.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Reuse of the condition-evaluation skill to determine the first true condition

## Workflow
1. [reuse skill: condition-evaluation | when: conditions are evaluated | provides: first true condition]
2. If the first true condition is `b` (train arrival), select **Yunbo Hotel**.
3. If the first true condition is not `b`, this skill does not apply and should be bypassed.

## Verification
Confirm the selected hotel is **Yunbo Hotel** when the lead guest arrives by train and this condition is the first true in the evaluation sequence, after delegating condition checking to the condition-evaluation skill.

## Constraints / Guardrails
- Only applies when condition `b` is the first true condition.
- Relies on the condition-evaluation skill to determine the first true condition.
- Does not handle cases where other conditions (a, c, d, e, f) are first true.

## Output
**Yunbo Hotel** if condition `b` is the first true condition in the evaluation sequence; otherwise, no selection is made by this skill.
