---
name: od-od04-h08
description: |
  Determines promotion based on customer membership status and subtotal threshold evaluation
---

# Membership Promotion Evaluation

## Purpose
Applies "Double points" promotion when the customer is a member (fact b) and the subtotal meets the CNY 200 threshold.

## When to Use
When evaluating promotions based on customer membership and subtotal requirements.

## Inputs / Expected Context
- Customer membership status (fact b)
- Order subtotal amount (numeric value)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: subtotal evaluation | provides: threshold validation]
2. If customer is a member (fact b) AND subtotal meets threshold (from step 1), apply "Double points".
3. If customer is a member (fact b) but subtotal does not meet threshold, continue to evaluate other conditions.
4. If customer is not a member, continue to evaluate other conditions.

## Verification
- Confirm "Double points" is applied when both membership (fact b) and subtotal ≥ CNY 200 are true.
- Validate numeric input handling and threshold comparison logic.

## Constraints / Guardrails
- Only evaluates membership (fact b) and subtotal (d) conditions.
- Assumes subtotal is calculated before discounts and shipping.
- Does not handle other conditions (a, c, e, f).

## Output
Promotion label: "Double points" if both fact b and subtotal ≥ CNY 200 are true, otherwise continues to next condition.
