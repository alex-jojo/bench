---
name: ht-ht01-h16
description: |
  **Skill for Future Cases:** Select Yunbo Hotel when the first true condition is train travel (b = true) and trip includes at least two people (f = true).
---

# Hotel Selection for HT-ht01-h16

## Purpose
Determine if Yunbo Hotel is the correct selection based on the first true condition from ordered evaluation and additional verification of trip size.

## When to Use
When evaluating a business trip itinerary for HT-ht01-h16 where the lead guest's intercity travel is by train and the trip includes multiple people.

## Inputs / Expected Context
- A business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: evaluating hotel selection conditions | provides: first true condition]
2. If the first true condition is **b** (train travel):
   a. Verify that **f** (trip includes at least two people) is also true
   b. If both are true, select **Yunbo Hotel**
3. If the first true condition is not **b**, follow default hotel selection logic

## Verification
- Confirm the shared skill correctly identifies the first true condition
- Validate that **b** and **f** are both true when selecting Yunbo Hotel
- Ensure no other conditions override this rule

## Constraints / Guardrails
- Only applies when **b** is the first true condition
- Requires explicit verification of **f** after condition evaluation
- Does not handle hotel selection for other condition combinations

## Output
**Yunbo Hotel** if conditions b and f are both true, otherwise follow default hotel selection logic
