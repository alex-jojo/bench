---
name: HT-ht03-h18
description: |
  **Provisional Skill for Instance H18 with Shared Evaluation Logic**
---

# Provisional Skill for Instance H18

## Purpose
Determine the correct hotel for this instance by delegating condition evaluation to a shared logic and ensuring the default does not select Hechuan Hotel.

## When to Use
When all six conditions (a–f) are false and the default hotel selection is required, but Hechuan Hotel must be explicitly excluded.

## Inputs / Expected Context
- A business trip itinerary with explicit values for conditions a–f (arrival time, train travel, consecutive nights, first visit, etc.).
- A list of hotel options (Songting, Yunbo, Hechuan, Qinglan) mapped to specific condition rules.
- Reuse of the shared condition-evaluation logic.

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a–f | provides: hotel selection based on first true condition]
2. If the shared evaluation determines the default hotel selection applies (all conditions false), explicitly exclude Hechuan Hotel from the final choice.

## Verification
- Confirm that conditions were evaluated in the exact order a → b → c → d → e → f using the shared logic.
- Verify that the first true condition's mapped hotel was selected, or the default if all are false.
- Ensure Hechuan Hotel is not selected when the default applies.

## Constraints / Guardrails
- Conditions must be evaluated strictly in the specified order (a, b, c, d, e, f).
- The default hotel is only used when all six conditions are false.
- No condition can override a previously evaluated true condition.
- Hechuan Hotel is explicitly excluded from the default selection.

## Output
The hotel selected based on the first true condition in the ordered evaluation sequence or the default hotel (excluding Hechuan Hotel).
