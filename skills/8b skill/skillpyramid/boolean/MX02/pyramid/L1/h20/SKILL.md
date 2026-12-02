---
name: mx-mx02-h20
description: |
  Handles priority determination with explicit urgency and workaround conditions
---

# Priority Determination (Urgency/Workaround)

## Purpose
Evaluates email priority when both no workaround (c) and urgent request (f) conditions are explicitly met, overriding standard priority logic through delegated e/d evaluation.

## When to Use
- Emails stating "no workaround" (c) and "urgent. Please act immediately" (f)
- When standard priority determinants (e, d, a, b) require delegation to a shared evaluation component

## Inputs / Expected Context
- Explicit statement of "no workaround" (c)
- Explicit request for urgent action (f)
- Standard priority determinants (e, d, a, b) as needed

## Workflow
[reuse skill: priority-determinant-e-d | when: standard determinants | provides: base priority]

1. **Check standard determinants**: Use priority-determinant-e-d to evaluate e/d/a/b
2. **Check for c + f**: If both "no workaround" and "urgent. Please act immediately" are explicitly stated → **P0**
3. **Default**: If none of the above → **P3**

## Verification
- Confirm P0 when both c and f are explicitly stated
- Validate standard determinants override when applicable
- Ensure P3 is only used when all conditions are unmet

## Constraints / Guardrails
- Prioritizes explicit c + f over standard determinants
- Requires exact phrasing of "no workaround" and "urgent. Please act immediately"
- Delegates e/d/a/b evaluation to priority-determinant-e-d

## Output
- Priority level (P0, P1, P2, or P3) based on explicit urgency and workaround conditions
