---
name: od-od12-h09
description: |
  Determines promotion eligibility by reusing the "CNY 20 off" condition evaluation logic.
---

# Promotion Evaluation for OD-od12-h09

## Purpose
Evaluate promotion eligibility using the standardized "CNY 20 off" condition prioritization logic.

## When to Use
When determining promotion eligibility for an order, delegate to the shared condition evaluation skill.

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
[reuse skill: condition-evaluation-cny20off | when: b, c, d evaluation | provides: promotion label]

## Verification
Confirm promotion label matches the shared skill's output for the same input conditions.

## Constraints / Guardrails
- Only evaluates conditions `b`, `c`, and `d` as defined in the shared skill.
- Does not consider `e` (store-brand item) or `f` (weekend) for promotion logic.
- This skill strictly delegates to the shared condition evaluation logic and does not reimplement any condition checks.

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
