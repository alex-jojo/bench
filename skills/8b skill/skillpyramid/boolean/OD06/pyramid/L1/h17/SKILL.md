---
name: od-od06-h17
description: |
  Selects promotion based on ordered conditions using shared evaluation logic
---

# Promotion Selection for Free Shipping

## Purpose
Applies "Free shipping" promotion when conditions are met, using shared condition evaluation logic.

## When to Use
- When determining promotions with ordered condition checks
- When conditions must be evaluated sequentially
- When "Free shipping" is the target promotion

## Inputs / Expected Context
- Three ordered conditions using all six facts (a, b, c, d, e, f) exactly once
- A default promotion ("No promotion")
- The six facts (a, b, c, d, e, f) with specific truth values

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions are checked | provides: first true condition promotion]
2. If any condition is true, apply its associated promotion
3. If all conditions are false, apply "No promotion" as default

## Verification
- Confirm "Free shipping" is applied when d (subtotal ≥ 200) is true
- Validate conditions are evaluated in specified order
- Ensure "No promotion" is used when all conditions are false

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion selection follows strict condition order
- Default promotion only applies when all conditions are false

## Output
The promotion selected by the first true condition or "No promotion" as default
