---
name: gift-box-packing-policy-framework
description: |
  High-level framework for determining required items and sealing conditions based on order attributes.
---

# Gift Box Packing Policy Framework

## Purpose
Provides a unified framework for determining required items and sealing conditions based on order attributes like member status, first_order, birthday, courier, and gift_wrap.

## When to Use
When packing gift boxes for orders with attributes: member (boolean), first_order (boolean), birthday (boolean), courier (boolean), gift_wrap (boolean).

## Inputs / Expected Context
- Order attributes: member (boolean), first_order (boolean), birthday (boolean), courier (boolean), gift_wrap (boolean)

## Workflow
1. **Determine required items** based on the following rules:
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true.
   - **x (Brand sticker)**: Required when `courier` is true.
   - **f (Extra cushioning pad)**: Required when `first_order` is true.
   - **a (Tea), b (Cookies)**: Required when `member` is true and `first_order` is true.
   - **c (Birthday card)**: Required when `birthday` is true.
   - **d (Tasting sample)**: Required when `courier` is true.
   - **y (Coaster)**: Never required (excluded in all profiles).
   - **Other items**: Required based on combinations of up to two attributes (e.g., `gift_wrap` and `birthday` for `a`, `b`, `d`).

2. **Pack** items based on the determined requirements, ensuring no extra items are included.

3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Verification
- Box contains exactly one unit of each required item
- No extra items are present
- All required items are included

## Constraints / Guardrails
- Items are packed based on explicit attribute conditions
- Sealing is restricted to exact one-unit per required item
- No item can be removed after packing
- Policy applies to all order profiles

## Output
A sealed gift box containing exactly one unit of each required item based on order attributes.
