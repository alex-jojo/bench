---
name: standard-non-birthday-gift-box-packing
description: |
  Abstract schema for including standard non-birthday gift items a, b, and d based on order attributes.
---

# Standard Non-Birthday Gift Box Packing Pattern

## Purpose
Capture the recurring task schema of including items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) in non-birthday gift boxes when triggered by attributes like `first_order`, `member`, or `courier`.

## When to Use
For non-birthday orders (`birthday: false`) where at least one of the following is true:
- `first_order: true`
- `member: true`
- `courier: true`

## Inputs / Expected Context
- Order attributes (`birthday`, `first_order`, `member`, `courier`)
- Shelf items (`a`, `b`, `d`)

## Workflow
1. Check if `birthday: false`.
2. If true, evaluate the presence of `first_order`, `member`, or `courier` attributes.
3. Include **exactly one unit each** of items `a`, `b`, and `d` if any of the above attributes are true.
4. Delegate to lower-level skills for attribute-specific rules (e.g., `courier: true` may require `f` for padding).

## Verification
- Confirm that the box contains `a`, `b`, and `d` if any of `first_order`, `member`, or `courier` are true.
- Ensure no unneeded items (e.g., `c`, `e`, `x`) are included for non-birthday orders.

## Constraints / Guardrails
- Excludes `c` (Birthday card) for non-birthday orders.
- Does not enforce rules for `gift_wrap` or `e` (Decorative ribbon) directly; those are handled by specialized skills.
- Assumes `a`, `b`, and `d` are standard non-birthday items unless overridden by attribute-specific rules.

## Output
A gift box containing `a`, `b`, and `d` (if applicable) for non-birthday orders, with no unneeded items.
