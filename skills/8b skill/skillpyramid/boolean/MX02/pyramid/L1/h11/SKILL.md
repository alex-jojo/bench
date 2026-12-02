---
name: mx-mx02-h11
description: |
  Determines priority when service failure and customer impact are explicitly reported, overriding other conditions.
---

# Priority Determinant (Service Failure + Customer Impact)

## Purpose
Evaluates email priority when service failure (a) and customer impact (b) are explicitly stated, triggering **P0** regardless of other conditions. Overrides deadline (d), executive sender (e), and urgent request (f) when applicable.

## When to Use
- Emails confirming service failure (a) and customer impact (b)
- When other conditions (d, e, f, c) are present but lower priority

## Inputs / Expected Context
- Confirmation of service failure (a)
- Explicit mention of customer impact (b)
- Optional presence of deadline (d), executive sender (e), or urgent request (f)

## Workflow
1. If **a** and **b** are confirmed → **P0** (overrides all other conditions)
2. If **a** or **b** are missing → [reuse skill: priority-determinant-e-d | when: e or d present | provides: P1/P0/P3 logic]
   - If **e** is true → **P1**
   - If **d** is true → **P1**
   - If **e** and **d** are true → **P0**
   - Default → **P3**

## Verification
- Confirm **P0** is assigned when both **a** and **b** are explicitly stated
- Validate that deadline (d), executive sender (e), and urgent request (f) are ignored in this case
- Ensure fallback logic correctly applies priority-determinant-e-d when **a** or **b** are missing

## Constraints / Guardrails
- Only applicable when **a** and **b** are explicitly confirmed
- Falls back to standard priority logic when **a** or **b** are missing
- Assumes priority-determinant-e-d handles e/d evaluation in fallback scenarios

## Output
- Priority level **P0** when both **a** and **b** are confirmed
- Falls back to priority-determinant-e-d logic otherwise
