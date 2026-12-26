---
name: OD-od11-h13
description: |
  **Provisional Skill for Instance H13**
---

# Check Subtotal and Apply No Promotion

## Purpose
Determine if the "No promotion" default applies based on merchandise subtotal threshold

## When to Use
When evaluating promotion eligibility for orders with merchandise subtotal < CNY 200

## Inputs / Expected Context
- Merchandise subtotal value (d)
- Promotion conditions hierarchy (must be checked in order)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating subtotal threshold for promotion eligibility | provides: boolean result for subtotal ≥ CNY 200]

## Workflow
1. [reuse skill: check-merchandise-subtotal-for-cny20-off]
2. If result is false (subtotal < CNY 200), apply "No promotion" default
3. If result is true, proceed to evaluate other conditions in hierarchy

## Verification
Confirm the subtotal value is correctly evaluated via the shared check skill, and "No promotion" is applied when threshold is not met

## Constraints / Guardrails
- This check only applies to the "No promotion" default case
- Must be evaluated before other conditions in the hierarchy
- Does not consider other factors like membership status, order channel, or weekend placement

## Output
"**No promotion**" when merchandise subtotal < CNY 200, or "proceed to next condition" when ≥ CNY 200
