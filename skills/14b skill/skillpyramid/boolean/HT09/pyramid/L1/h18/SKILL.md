---
name: HT-ht09-h18
description: |
  **Provisional Skill:** Select Hechuan Hotel when condition c is true.
---

# Provisional Skill for Hotel Selection Based on Condition c

## Purpose
Select **Hechuan Hotel** when the booking covers at least three consecutive nights (condition c is true), using a shared condition evaluation mechanism.

## When to Use
When the task requires selecting a hotel based on the evaluation of ordered logical conditions, and condition c (≥3 consecutive nights) is the first true condition.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Access to the shared condition evaluation skill

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. If the result from the shared skill is **c**, select **Hechuan Hotel**.
3. If the result is not **c**, follow the default hotel selection logic or other condition-specific rules.

## Verification
Confirm that the shared skill correctly identifies **c** as the first true condition and that **Hechuan Hotel** is selected in this case.

## Constraints / Guardrails
- Only selects **Hechuan Hotel** when **c** is the first true condition.
- Relies on the shared skill for condition evaluation order and result.
- Does not handle other condition-to-hotel mappings explicitly.

## Output
**Hechuan Hotel** if condition **c** is the first true condition; otherwise, follow default/handoff logic.
