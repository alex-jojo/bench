---
name: OD-od02-h09
description: |
  Applies "Double points" promotion when app placement (c) and subtotal ≥200 (d) conditions are met, using shared condition evaluation logic.
---

# OD-od02-h09

## Purpose
Applies "Double points" promotion if the order was placed through the app (c) and the subtotal is at least CNY 200 (d), using shared condition evaluation logic.

## When to Use
When determining promotions based on app placement and subtotal, leveraging shared condition evaluation.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Three ordered conditions using the six facts exactly once.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: c and d are true | provides: promotion selection]
2. If the first true condition is c (app) and d (subtotal ≥200), apply "Double points".
3. If none of the conditions are met, apply "No promotion".

## Verification
Confirm promotion selection by checking the order of conditions and ensuring each fact is used exactly once.

## Constraints / Guardrails
- Conditions must be evaluated in strict order.
- Each of the six facts must be used exactly once across the three conditions.

## Output
Promotion label: "Double points" or "No promotion".
