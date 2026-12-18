# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes like gift wrapping and delivery method, then seal the box with exactly one unit of each required item.

## Possible Strategies
1. Analyze order attributes (gift_wrap, courier) to select required items
2. Verify item requirements against explicit policy rules
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- Always include: 
  - `f` (Extra cushioning pad) when courier is true
  - `x` (Brand sticker) when member or first_order is true
  - `y` (Coaster) when member or first_order is true
- Conditional inclusions:
  - `a` (Tea) when member is true, first_order is true, or first_order is false
  - `b` (Cookies) when first_order is true, member is true, or first_order is false
  - `c` (Birthday card) when birthday is true
  - `d` (Tasting sample) when gift_wrap or first_order is true
  - `e` (Decorative ribbon) when gift_wrap or first_order is true
- Avoid:
  - `e` when gift_wrap is false
  - `x` when gift_wrap is false
  - `y` when gift_wrap is false

## Execution Checklist
- Check if `gift_wrap` is true (it is in this case)
- Verify `courier` is true (it is in this case)
- Pack exactly one unit of each required item:
  - `a` (Tea) - first_order is false
  - `b` (Cookies) - first_order is false
  - `d` (Tasting sample) - gift_wrap is true
  - `e` (Decorative ribbon) - gift_wrap is true
  - `f` (Extra cushioning pad) - courier is true
- Ensure no other items are packed
- Call seal() when the box contains exactly these items

## Cautions
- Do not include `x` or `y` when gift_wrap is false
- Verify all conditions against explicit policy rules
- Reserve one call to seal the box
- Avoid adding extra items beyond required ones

Current observations and environment feedback always override this skill.