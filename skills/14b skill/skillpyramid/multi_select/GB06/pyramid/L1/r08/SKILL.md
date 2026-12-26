---
name: multi-select-gb06-r08
description: |
  Gift-Packing Skill (Instance: profile-28) with reuse for first-order items
---

# Gift-Packing Skill (Instance: profile-28)

## Purpose
Pack gift boxes for first-time customers with base items, and add wrapping/courier-specific items based on order attributes.

## When to Use
When processing orders with profile-28 configuration (birthday: false, member: false, first_order: true, gift_wrap: true, courier: true).

## Inputs / Expected Context
- Order slip with attributes: first_order: true, gift_wrap: true, courier: true
- Shelf items a (Tea), b (Cookies), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: base items for first-time customers]
2. If gift_wrap: true, pack item e (Decorative ribbon) using pack("e")
3. If courier: true, pack item f (Extra cushioning pad) using pack("f")
4. Seal the box only after all required items are packed

## Verification
- Confirm box contains items a, b, d (via reuse skill) and e, f (if conditions met)
- Ensure no extra items are included beyond these
- Verify task_success is true only when all required items are present

## Constraints / Guardrails
- Reuse skill only when first_order: true is explicitly confirmed
- Do not assume other attributes (birthday, member) affect item inclusion
- Courier and gift_wrap conditions are independent of first_order handling

## Output
A gift box containing:
- Tea (a), Cookies (b), Tasting sample (d) for first-time customers
- Decorative ribbon (e) if gift_wrap: true
- Extra cushioning pad (f) if courier: true
