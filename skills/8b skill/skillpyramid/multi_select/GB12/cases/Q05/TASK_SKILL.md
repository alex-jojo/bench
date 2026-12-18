# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes when gift wrapping is requested.

## Possible Strategies
1. Apply the fixed packing policy from retrieved rules to current order attributes
2. Pack exactly one unit of each required item
3. Seal the box when all required items are included

## Retrieved Lessons
- Gift wrapping (gift_wrap=true) requires: 
  - Tasting sample (d) and Decorative ribbon (e) by default
  - Tea (a) and Cookies (b) when first_order is false
- Never include: 
  - Birthday card (c) when birthday is false
  - Brand sticker (x) or Coaster (y) when member/first_order is false
- Always include Extra cushioning pad (f) only if courier is true

## Execution Checklist
- Check if gift_wrap is true (current profile)
- Pack one unit of each required item:
  - Tea (a) - first_order is false
  - Cookies (b) - first_order is false
  - Tasting sample (d) - gift_wrap is true
  - Decorative ribbon (e) - gift_wrap is true
- Confirm no other items are packed
- Call seal() when box contains exactly these four items

## Cautions
- Do not add extra items when gift_wrap is false
- Verify courier status before including Extra cushioning pad (f)
- Ensure no items are missed from the required list
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.