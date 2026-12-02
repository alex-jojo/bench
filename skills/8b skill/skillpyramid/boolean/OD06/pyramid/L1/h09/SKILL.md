---
name: od-od06-h09
description: |
  Applies promotion selection using shared condition evaluation logic
---

# Promotion Selection for Instance H09

## Purpose
Selects the appropriate promotion based on ordered conditions using shared evaluation logic. This skill applies the default promotion when all conditions are false.

## When to Use
- When evaluating promotions for an instance with no prior orders
- When membership status is "Regular customer"
- When order was placed via Website
- When subtotal is below CNY 200
- When no store-brand items are included
- When order was placed on a weekday

## Inputs / Expected Context
- Three ordered conditions: 
  1. (a AND b AND c) OR (d AND e) OR f
  2. (a AND b) OR (d AND e) OR f
  3. (a AND c) OR (d AND e) OR f
- Default promotion: "No promotion"
- Facts: a=false, b=false, c=false, d=false, e=false, f=false

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions are ordered and evaluated sequentially | provides: promotion selection based on first true condition]

## Verification
- Confirm "No promotion" is applied when all conditions are false
- Validate that conditions are evaluated in the specified order
- Ensure default promotion is used when no conditions are met

## Constraints / Guardrails
- Conditions must follow the exact order defined in the workflow
- All six facts must be used exactly once across conditions
- Default promotion is only used when all conditions are false
- Condition syntax must use the specified facts with AND/OR operators

## Output
"No promotion" (default applied when all conditions are false)
