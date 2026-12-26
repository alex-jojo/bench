---
name: multi-select-gb02-r06
description: |
  Gift Box Packing Rules Based on Order Attributes with Shared Tea/Cookies
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Packs gift boxes according to order attributes while reusing the shared operation of always including Tea (a) and Cookies (b).

## When to Use
- When processing gift wrapping orders with specific delivery and membership attributes
- After initializing the box with required base items

## Inputs / Expected Context
- Order attributes: member, birthday, courier, gift_wrap, first_order
- Shelf inventory containing items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base initialization | provides: mandatory Tea and Cookies]
2. Pack additional items based on order attributes:
   - If `courier` is true → pack f (Extra cushioning pad)
   - If `gift_wrap` is true → pack e (Decorative ribbon)
   - If `birthday` is true → pack c (Birthday card)
   - If `member` is true → pack x (Brand sticker)
   - If `first_order` is true → pack y (Coaster) (conditional based on untested scenarios)
3. Seal the box only when it contains exactly the required items (no extras, no omissions)

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Verify conditional items are present based on order attributes
- Ensure no unneeded items are included

## Constraints / Guardrails
- Must be used after the always-pack-tea-and-cookies skill
- Cannot be combined with skills that conditionally add "a" or "b"
- Must respect the 12-call limit including sealing

## Output
- Sealed box with mandatory Tea (a) and Cookies (b), plus conditionally required items based on order attributes
