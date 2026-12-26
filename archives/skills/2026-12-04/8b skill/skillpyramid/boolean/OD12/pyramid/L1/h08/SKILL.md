---
name: OD-od12-h08
description: |
  Determines the "Double points" promotion when the customer's first order (a) and membership status (b) are both true, using the shared condition evaluation logic for promotion eligibility.
---

# Promotion Determination for "Double Points"

## Purpose
Evaluate if the "Double points" promotion applies when the customer's first order (a) and membership status (b) are both true, using shared condition evaluation logic.

## When to Use
When determining promotion eligibility for an order where the customer's first order (a) and membership status (b) are both true, and other conditions are irrelevant.

## Inputs / Expected Context
- Customer's first order status (`a`)
- Membership status (`b`)

## Workflow
1. Check if the customer has no prior orders (`a`). If false, return "No promotion".
2. If `a` is true, reuse the shared condition evaluation logic for `b`. If the shared logic returns true for `b`, apply "Double points".
3. If the shared logic returns false for `b`, return "No promotion".

## Verification
Confirm "Double points" is applied when both `a` and `b` are true. Validate that other conditions (e.g., store-brand items, weekend orders) are not evaluated here.

## Constraints / Guardrails
- This skill only handles "Double points" promotion logic based on `a` and `b`.
- Other promotions are managed by separate skills.
- Uses shared condition evaluation logic from `condition-evaluation-cny20off`.

## Output
Promotion label: "Double points" if both `a` and `b` are true; otherwise "No promotion".

[reuse skill: condition-evaluation-cny20off | when: b | provides: promotion eligibility]
