---
name: multi-select-gb06-r17
description: |
  Gift-Packing Skill for Profile-15 with first-order item delegation
---

# Gift-Packing Skill for Profile-15

## Purpose
Pack gift boxes for Profile-15 customers with conditional item inclusion based on order attributes, delegating first-order requirements to the `conditional-first-order-items` atomic skill.

## When to Use
When processing gift-packing tasks for Profile-15 customers with explicit order attributes (birthday, first_order, gift_wrap).

## Inputs / Expected Context
- Order slip with attributes: birthday, first_order, gift_wrap
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon)
- Access to [reuse skill: conditional-first-order-items | when: first_order: true | provides: Tea, Cookies, Tasting Sample inclusion]

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: Tea, Cookies, Tasting Sample inclusion]
2. Pack `c` (Birthday card) if `birthday` is true
3. Pack `e` (Decorative ribbon) if `gift_wrap` is true
4. Avoid `y` (Coaster) and other unneeded items
5. Seal only when all required items are present

## Verification
- Confirm box contains:
  - `c` when birthday: true
  - `e` when gift_wrap: true
  - `a`, `b`, `d` when first_order: true (via reuse)
- Ensure no unneeded items (y, x, f) are present

## Constraints / Guardrails
- Only applies to Profile-15 customers
- Depends on explicit first_order: true detection for item delegation
- Maintains original gift_wrap → e (ribbon) relationship
- Does not handle courier or member-specific logic

## Output
A gift box containing:
- `c` (Birthday card) if birthday: true
- `e` (Decorative ribbon) if gift_wrap: true
- `a` (Tea), `b` (Cookies), `d` (Tasting sample) if first_order: true
- No other items
