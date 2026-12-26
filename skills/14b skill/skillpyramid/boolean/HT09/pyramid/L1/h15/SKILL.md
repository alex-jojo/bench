---
name: HT-ht09-h15
description: |
  **Skill Induction for Instance H15 with Condition Evaluation**
---

# Skill Induction for Instance H15

## Purpose
Determine the correct hotel by evaluating conditions in sequence and applying instance-specific rules, particularly ruling out Yunbo Hotel when condition d is true.

## When to Use
When processing hotel selection for a business trip where condition d (arrival after 22:00 on check-in date) may apply, and Yunbo Hotel must be excluded if d is true.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence of conditions [a, e AND d, b, c, default]
- Hotel selection rules mapped to conditions (external context)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. If the first true condition is **d** (arrival at or after 22:00 on check-in date), **exclude Yunbo Hotel** as the correct label.
3. If the first true condition is **a**, **e AND d**, **b**, or **c**, apply the corresponding hotel selection rule (external context).
4. If all conditions are false, use the default hotel (Qinglan Hotel).

## Verification
- Confirm condition evaluation follows the sequence [a, e AND d, b, c, default].
- Verify Yunbo Hotel is excluded when d is true (as in trajectory H15).
- Ensure hotel selection aligns with the first true condition's mapping.

## Constraints / Guardrails
- Requires full condition set (a-f) to be available.
- Does not handle hotel selection mappings directly—relies on external rules.
- Excludes Yunbo Hotel explicitly when d is true.

## Output
The correct hotel label, with Yunbo Hotel ruled out if condition d is true.
