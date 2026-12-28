---
name: OD-od11-h15
description: |
  Determines the correct promotion based on order conditions, delegating to the "CNY 20 off" rule when applicable.
---

# OD-od11-h15

## Purpose
Evaluate order conditions to apply the correct promotion, delegating to the "CNY 20 off" rule when applicable.

## When to Use
- When the order meets the criteria for "CNY 20 off" (subtotal ≥ CNY 200 and store-brand item)
- Or when none of the three conditions are met, defaulting to "No promotion"

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item included (true/false)
- f: Order placed on Saturday/Sunday (true/false)

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion]
2. If the above reuse is not triggered, evaluate the three conditions in order:
   a. If (a and e) is true → apply "Double points"
   b. If (b and e) is true → apply "CNY 20 off"
   c. If (f) is true → apply "Free shipping"
3. If none of the conditions are met → apply "No promotion"

## Verification
- Confirm the subtotal meets the threshold (≥ CNY 200) and includes a store-brand item for "CNY 20 off".
- Validate the three conditions are evaluated in sequence.
- Ensure the default "No promotion" is applied when no conditions are met.

## Constraints / Guardrails
- The "CNY 20 off" promotion takes precedence over other conditions if applicable.
- The three conditions must be structured to exclude scenarios where e is false.
- The default "No promotion" is applied only when none of the conditions are met.

## Output
The correct promotion applied based on the order's conditions.
