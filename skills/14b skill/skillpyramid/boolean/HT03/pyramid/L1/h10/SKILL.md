---
name: HT-ht03-h10
description: |
  **Skill for Future Cases:** Maps conditions `e = true` (first visit) and `d = true` (late-night arrival) to **Songting Hotel**, leveraging shared condition evaluation logic.
---

# Hotel Selection for First-Time Late Arrivals

## Purpose
Select **Songting Hotel** when the lead guest is visiting the destination for the first time **and** arrives after 22:00 on the check-in date, using the shared condition evaluation framework.

## When to Use
When the lead guest meets both:
- `e = true` (first visit to the destination)
- `d = true` (arrival at or after 22:00 on the check-in date)

## Inputs / Expected Context
- Business trip itinerary with explicit values for conditions `e` and `d`
- Access to the shared `condition-evaluation-for-hotel-selection` logic

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: hotel selection based on first true condition]
2. If `e = true` and `d = true` are the first true conditions in the evaluation sequence, select **Songting Hotel**.

## Verification
- Confirm that the shared condition evaluation logic was used.
- Verify that `e = true` and `d = true` were the first applicable conditions in the sequence a → b → c → d → e → f.

## Constraints / Guardrails
- This rule only applies if no earlier conditions (a, b, c, or d) are true.
- The shared evaluation logic must be strictly followed for correct ordering.

## Output
**Songting Hotel** if `e = true` and `d = true` are the first applicable conditions; otherwise, the result from the shared evaluation logic.
