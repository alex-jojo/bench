---
name: HT-ht01-h13
description: |
  Select Qinglan Hotel when condition d (arrival ≥22:00 on check-in date) is the first true condition in priority order.
---

# Hotel Selection for Instance H13

## Purpose
Select Qinglan Hotel when the first true condition in the priority order (a > d > e > c > b > f) is condition d (arrival ≥22:00 on check-in date).

## When to Use
When evaluating a business trip itinerary for instance H13, specifically when condition d is the first true condition in the priority order.

## Inputs / Expected Context
- A business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: evaluating condition priority | provides: first true condition]
2. If the first true condition is **d** (arrival ≥22:00 on check-in date), select **Qinglan Hotel**.
3. If the first true condition is not **d**, apply other instance-specific rules (not defined in this skill).

## Verification
- Confirm the reuse skill correctly identifies the first true condition
- Validate that Qinglan Hotel is selected only when **d** is the first true condition
- Ensure no other conditions override this rule in this instance

## Constraints / Guardrails
- Only applies to instance H13
- Requires all six facts (a-f) to be explicitly defined
- Does not handle hotel selection for other conditions

## Output
**Qinglan Hotel** when condition d is the first true condition in priority order
