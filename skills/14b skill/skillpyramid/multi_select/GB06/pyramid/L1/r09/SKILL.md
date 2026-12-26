---
name: multi-select-gb06-r09
description: |
  Gift-Packing Skill (Provisional)
---

# Gift-Packing Skill (Provisional)

## Purpose
Pack gift boxes according to order attributes including conditional item inclusion, gift wrapping, and delivery requirements.

## When to Use
When processing a gift box packing task with an order slip specifying attributes like first_order, gift_wrap, courier, birthday, and member status.

## Inputs / Expected Context
- Order slip with attributes: first_order, gift_wrap, courier, birthday, member
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. **First-order items**: If `first_order: true`, [reuse skill: conditional-first-order-items | when: first_order: true | provides: includes a, b, d]
2. **Gift wrapping**: If `gift_wrap: true`, include **e (Decorative ribbon)**. May also include **a (Tea)** and **b (Cookies)** based on additional context (unconfirmed).
3. **Courier delivery**: If `courier: true`, include **f (Extra cushioning pad)**.
4. **Birthday occasion**: If `birthday: true`, include **c (Birthday card)** (untested possibility).
5. **Member perks**: If `member: true`, consider including **x (Brand sticker)** (untested possibility).
6. Seal the box only when all required items are included and no extras.

## Verification
- Confirm the box contains:
  - **a, b, d** if `first_order: true` (via reuse reference)
  - **e** if `gift_wrap: true`
  - **f** if `courier: true`
- Ensure no unneeded items are included (e.g., **c**, **x**, **y** unless explicitly required)

## Constraints / Guardrails
- Reuse reference to `conditional-first-order-items` only applies when `first_order: true` is explicitly confirmed
- Gift wrap and courier conditions are independent of first_order logic
- Birthday, member, and untested items (**c**, **x**, **y**) remain unverified and should not be assumed required

## Output
A gift box containing:
- Items a (Tea), b (Cookies), d (Tasting sample) if `first_order: true`
- Item e (Decorative ribbon) if `gift_wrap: true`
- Item f (Extra cushioning pad) if `courier: true`
- No unneeded items
