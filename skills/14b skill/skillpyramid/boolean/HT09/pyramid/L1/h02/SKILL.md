---
name: HT-ht09-h02
description: |
  **Skill Induction:** Select Songting Hotel when the first true condition is e AND d.
---

# Skill Induction

## Purpose
Select **Songting Hotel** when the first true condition in the ordered sequence is **e AND d** (first visit + arrival after 22:00).

## When to Use
When evaluating hotel selection for trajectory **H02** and the first true condition is **e AND d**.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence [a, e AND d, b, c, default]

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation | provides: first true condition identifier]
2. If the result is **e AND d**, select **Songting Hotel**
3. If the result is another condition, follow the corresponding hotel selection rule (handled by other skills)

## Verification
Confirm the shared skill correctly identifies **e AND d** as the first true condition, and **Songting Hotel** is selected accordingly.

## Constraints / Guardrails
- Only applies when **e AND d** is the first true condition
- Does not override other condition-to-hotel mappings
- Requires complete condition set (a-f) to be available

## Output
**Songting Hotel** when **e AND d** is the first true condition
