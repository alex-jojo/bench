---
name: od-od04-h10
description: |
  Evaluates promotions based on app usage (c), store-brand items (e), and weekend placement (f) conditions
---

# Promotion Evaluation for App, Store-Brand, and Weekend Orders

## Purpose
Determines applicable promotions by evaluating app usage, store-brand items, and weekend order conditions in sequence.

## When to Use
When assessing promotions for orders meeting specific conditions: app placement (c), store-brand items (e), or weekend placement (f).

## Inputs / Expected Context
- Order placement method (c: app)
- Store-brand item inclusion (e: true/false)
- Order day (f: Saturday/Sunday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check if order was placed via app ([reuse skill: check-subtotal-threshold | when: d | provides: subtotal ≥ CNY 200])
2. If app placement (c) is true, apply "Free shipping" promotion.
3. If app placement is false, check if order includes store-brand item (e):
   - If true, apply "Double points" promotion.
   - If false, check if order was placed on weekend (f):
     - If true, apply "CNY 20 off" promotion.
     - If false, default to "No promotion".

## Verification
- Confirm "Free shipping" applies when app (c) is true.
- Validate "Double points" for store-brand items (e) when app condition fails.
- Ensure "CNY 20 off" is triggered for weekend orders (f) when prior conditions fail.
- Confirm "No promotion" as default when all conditions fail.

## Constraints / Guardrails
- Only evaluates conditions c, e, f in that order.
- Delegates subtotal threshold evaluation (d) to dedicated skill.
- Assumes conditions are mutually exclusive and ordered as c → e → f.

## Output
Promotion label: "Free shipping" (c), "Double points" (e), "CNY 20 off" (f), or "No promotion" (default)
