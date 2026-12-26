---
name: HT-ht09-h11
description: |
  **Skill for Instance H11** with condition evaluation reuse
---

# Hotel Selection for Instance H11

## Purpose
Select **Songting Hotel** when condition **a** (meeting starts before 09:00) is the first true condition in the ordered evaluation sequence [a, e AND d, b, c, default].

## When to Use
When evaluating hotel selection for a trip where the lead guest's first meeting after check-in starts strictly before 09:00.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence [a, e AND d, b, c, default]
- Hotel selection rules mapped to conditions

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: evaluating conditions | provides: first true condition identifier]
2. If the returned condition is **a**, select **Songting Hotel**
3. If the returned condition is **e AND d**, **b**, **c**, or default, apply corresponding hotel selection rules (unresolved in this instance)

## Verification
- Confirm the shared skill correctly identifies **a** as the first true condition
- Validate **Songting Hotel** is selected when **a** is true
- Ensure other condition mappings are handled by corresponding skills

## Constraints / Guardrails
- Only maps **a** → **Songting Hotel** in this instance
- Other condition mappings remain unresolved
- Requires complete condition set (a-f) for evaluation

## Output
**Songting Hotel** when condition **a** is the first true condition in the sequence
