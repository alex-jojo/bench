# Gift Box Packing Policy with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for gift box packing based on order attributes, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Use attribute-based rules to identify required items:
   - `gift_wrap` (true) → pack e (Decorative ribbon), x (Brand sticker)
   - `courier` (true) → pack f (Extra cushioning pad)
   - `birthday` (true) → pack c (Birthday card)
   - `first_order` (true) → pack b (Cookies), d (Tasting sample)
2. Verify no unneeded items are included (e.g., y (Coaster) is never required)
3. Reserve one call to seal the box after confirming exact item counts

## Retrieved Lessons
- From `conditional-item-inclusion`: 
  - `gift_wrap` requires e and x
  - `courier` requires f
  - `birthday` requires c
  - `first_order` requires b and d
- From `multi-select-gb11-r12`: 
  - Add unique rule for `first_order` requiring b and d
  - Exclude y (Coaster) as never required

## Execution Checklist
- **Check order attributes**: birthday, courier, first_order, gift_wrap are all true
- **Pack items**:
  - pack("e") for gift_wrap
  - pack("x") for gift_wrap
  - pack("f") for courier
  - pack("c") for birthday
  - pack("b") for first_order
  - pack("d") for first_order
- **Verify box** contains exactly: e, x, f, c, b, d (no extras, no omissions)
- **Seal** when calls_left ≥ 1

## Cautions
- Avoid packing y (Coaster) or any items not specified in the attribute rules
- Ensure no item is packed more than once
- Confirm all required items are included before sealing
- If any attribute condition changes, re-evaluate required items

Current observations and environment feedback always override this skill.