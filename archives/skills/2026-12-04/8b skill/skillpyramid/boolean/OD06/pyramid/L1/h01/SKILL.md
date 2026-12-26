---
name: od-od06-h01
description: |
  Applies "Free shipping" promotion when first order condition is met using shared condition evaluation logic
---

# Free Shipping Promotion Rule

## Purpose
Applies the "Free shipping" promotion when the first order condition (a) is true, using shared condition evaluation logic.

## When to Use
- When evaluating promotions for first-time orders
- When "Free shipping" is the target promotion
- When conditions must be checked in sequence

## Inputs / Expected Context
- The six facts (a, b, c, d, e, f) used exactly once across conditions
- A default promotion (though not used in this specific rule)
- The ordered conditions to evaluate

## Workflow
[reuse skill: condition-evaluation-logic | when: evaluating promotions with ordered conditions | provides: sequential condition checking]

1. Pass conditions and default promotion to shared evaluation logic
2. The shared logic evaluates conditions in sequence and returns the applicable promotion

## Verification
- Confirm "Free shipping" is applied when a (first order) is true
- Validate that conditions are evaluated in sequence
- Ensure the shared logic handles condition ordering and termination

## Constraints / Guardrails
- Must use the shared condition evaluation logic
- Conditions must follow the specified order
- Only applies to "Free shipping" promotion
- Requires exact use of the six facts across conditions

## Output
"Free shipping" promotion when a (first order) is true, or default promotion if all conditions are false
