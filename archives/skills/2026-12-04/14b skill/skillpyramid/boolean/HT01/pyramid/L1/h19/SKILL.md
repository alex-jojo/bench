---
name: HT-ht01-h19
description: |
  **Skill for Instance H19** with condition evaluation reuse
---

# Evaluate Conditions for Qinglan Hotel Selection (HT-ht01-h19)

## Purpose
Select **Qinglan Hotel** when condition **a AND b** are both true, using the shared condition evaluation mechanism.

## When to Use
When processing a business trip itinerary where **a** (meeting before 09:00) and **b** (train arrival) are both explicitly true.

## Inputs / Expected Context
- A business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: checking condition priority order | provides: first true condition]
2. If the evaluation returns **a** as the first true condition, verify **b** is also true.
3. If both **a** and **b** are true, select **Qinglan Hotel**.
4. If any condition fails, apply default hotel selection logic.

## Verification
- Confirm the evaluation skill returns **a** as the first true condition.
- Validate **b** is true in the itinerary.
- Ensure **Qinglan Hotel** is selected only when both **a** and **b** are true.

## Constraints / Guardrails
- Only applies when **a** is the first true condition and **b** is also true.
- Does not handle hotel selection for other condition combinations.
- Requires explicit definitions for all six facts (a-f).

## Output
**Qinglan Hotel** if **a AND b** are true; otherwise, default hotel selection applies.
