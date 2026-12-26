---
name: multi-select-gb06-r13
description: |
  Skill: Gift Box Packing Policy (Profile-14) with conditional first-order item reuse
---

# Gift Box Packing Policy (Profile-14)

## Purpose
Pack gift boxes according to conditional rules involving membership, first orders, and gift wrapping, with reusable first-order item inclusion logic.

## When to Use
When processing gift box orders with specific attribute combinations (member status, first_order flag, gift_wrap selection).

## Inputs / Expected Context
- Order slip with attributes: birthday, member, first_order, gift_wrap, courier
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: includes a, b, d]
2. If gift_wrap: true, pack item e (Decorative ribbon) using pack("e")
3. Seal the box after all required items are added, ensuring no extraneous items are included

## Verification
Confirm the box contains:
- Exactly one unit each of a, b, d when first_order: true (via reuse reference)
- Item e when gift_wrap: true
- No other items unless explicitly required by other rules

## Constraints / Guardrails
- Only applies to gift box packing scenarios
- Does not handle birthday-specific items unless explicitly required
- Reuse reference only activates when first_order: true is explicitly confirmed
- Separately handles gift_wrap: true requirements for decorative ribbon

## Output
A gift box containing:
- Tea (a), Cookies (b), Tasting sample (d) if first_order: true
- Decorative ribbon (e) if gift_wrap: true
- No other items unless required by other rules
