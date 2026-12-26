---
name: od-od06-h20
description: |
  Applies "Free shipping" promotion when app-based and store-brand item conditions are met, leveraging shared condition evaluation logic
---

# Free Shipping Promotion Rule

## Purpose
Applies the "Free shipping" promotion when specific conditions are met, leveraging shared condition evaluation logic

## When to Use
- When evaluating promotions with app-based and store-brand item conditions
- When conditions must be checked in sequence against shared evaluation logic

## Inputs / Expected Context
- Conditions c (app) and e (store-brand item)
- Default promotion "No promotion"
- Access to shared condition evaluation logic

## Workflow
[reuse skill: condition-evaluation-logic | when: c AND e | provides: promotion selection]
1. Evaluate conditions in sequence using shared logic
2. If c (app) AND e (store-brand item) is true, apply "Free shipping"
3. If no conditions are met, use default "No promotion"

## Verification
- Confirm "Free shipping" is applied when both c and e are true
- Validate condition sequence follows shared evaluation logic
- Ensure default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must follow the shared evaluation sequence
- Only conditions c and e are used in this specific rule
- Default promotion is only used when all conditions are false
- Must maintain compatibility with shared condition evaluation logic

## Output
The promotion selected by the first true condition or the default promotion
