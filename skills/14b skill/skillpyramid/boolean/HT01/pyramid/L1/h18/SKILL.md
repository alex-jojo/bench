---
name: HT-ht01-h18
description: |
  Select Qinglan Hotel when first true condition is e (first visit) and b (train arrival) are both true.
---

# Select Qinglan Hotel for First Visit via Train

## Purpose
Apply hotel selection rule for Qinglan Hotel when the lead guest's first visit (e) and train arrival (b) are both true, based on condition evaluation.

## When to Use
When the condition evaluation identifies e (first visit) as the first true condition and b (train arrival) is also true.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse reference to `evaluate-conditions-for-hotel-selection`

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. Check if the first true condition is e (first visit)
3. If e is true, verify that b (train arrival) is also true
4. If both e and b are true, select Qinglan Hotel
5. If any condition fails, apply default hotel selection logic

## Verification
- Confirm condition evaluation is delegated to `evaluate-conditions-for-hotel-selection`
- Validate that Qinglan Hotel is selected only when e and b are both true
- Ensure no other conditions override this rule

## Constraints / Guardrails
- Requires explicit confirmation of both e and b being true
- Cannot override condition evaluation order
- Only applicable when e is the first true condition

## Output
Qinglan Hotel when first true condition is e and b is also true
