---
name: HT-ht01-h14
description: |
  Selects Qinglan Hotel when condition e (first visit) is the first true rule in ordered evaluation.
---

# Hotel Selection for First-Time Visitors

## Purpose
Select **Qinglan Hotel** when condition e (first visit to destination) is the first true condition in the priority sequence (a > d > e > c > b > f).

## When to Use
When the lead guest's itinerary indicates their first visit to the destination city (e = true) and no higher-priority conditions (a, d) are met.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) defined
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: determining first true condition | provides: ordered condition evaluation]
2. If the evaluation result is **condition e**, select **Qinglan Hotel**
3. If any higher-priority condition (a, d) was true, defer to the corresponding hotel rule

## Verification
- Confirm evaluation skill returns condition e as the first true rule
- Validate Qinglan Hotel is selected only when e is the highest-priority true condition
- Ensure no lower-priority conditions override e in this scenario

## Constraints / Guardrails
- Only applies when condition e is the first true rule
- Requires evaluation skill to correctly prioritize conditions
- Does not handle hotel selection for other conditions (a, d, c, b, f)

## Output
**Qinglan Hotel** when condition e is the first true rule in the priority sequence
