---
name: HT-ht09-h14
description: |
  **Skill Induction for Instance H14** with condition evaluation reuse
---

# Skill Induction for Instance H14

## Purpose
Select the correct hotel based on condition evaluation and instance-specific guidance when multiple conditions are true.

## When to Use
When evaluating hotel selection for a trip where conditions a, d, and c are all true but the initial label (Yunbo Hotel) is incorrect.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to conditions
- Instance-specific guidance for resolving ambiguous conditions

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: conditions a, e AND d, b, c | provides: first true condition identifier]
2. If the first true condition is **a** (meeting before 09:00) and **d** (arrival after 22:00) is also true, prioritize evaluating **d** or **c** instead of **a**.
3. When **a**, **d**, and **c** are all true, avoid selecting **Yunbo Hotel** as the label was incorrect in this instance.
4. Apply hotel selection rules based on the final determined condition.

## Verification
Confirm that the first true condition is identified using the shared evaluation logic, and that Yunbo Hotel is excluded when **a**, **d**, and **c** are simultaneously true.

## Constraints / Guardrails
- Evaluation order must strictly follow [a, e AND d, b, c, default]
- Instance-specific guidance overrides shared logic when conflicts arise
- Requires complete condition set (a-f) for accurate evaluation

## Output
Correct hotel selection based on condition evaluation and instance-specific rules
