---
name: HT-ht09-h12
description: |
  **Skill:** Select Yunbo Hotel if train arrival (b) and first visit (e) are both true, using shared condition evaluation.
---

# Hotel Selection for HT-ht09-h12

## Purpose
Select **Yunbo Hotel** when the lead guest arrives by **train** (b) and it's their **first visit** (e), using the shared condition evaluation logic.

## When to Use
When evaluating hotel selection for a trip where the lead guest arrives by train and is visiting the destination for the first time.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence [a, e AND d, b, c, default]
- Hotel selection rules mapped to conditions

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation | provides: first true condition identifier]
2. If the first true condition is **b (train arrival)** and **e (first visit)** is true, select **Yunbo Hotel**.
3. Otherwise, follow the default behavior or other condition-specific rules.

## Verification
- Confirm the first true condition is correctly identified via the shared evaluation logic.
- Validate that **Yunbo Hotel** is selected only when **b** is true and **e** is true.

## Constraints / Guardrails
- Requires access to condition values (a-f) for evaluation.
- Only applies **Yunbo Hotel** when **b** and **e** are both true.
- Does not override other condition-specific hotel rules.

## Output
**Yunbo Hotel** if conditions b and e are true; otherwise, follow default or other condition-based rules.
