# Gift Box Packing Policy for Gift Wrap and Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on gift_wrap and courier attributes, then seal the box with exactly one unit of each required item.

## Possible Strategies
1. Confirm order attributes: gift_wrap=true, courier=true, birthday=false, member=false, first_order=false
2. Apply conditional-item-inclusion rules for gift_wrap:
   - Pack e (Decorative ribbon) when gift_wrap is true
3. Apply courier-specific rule:
   - Pack f (Extra cushioning pad) when courier is true
4. Verify no other items (a, b, c, d, x, y) are required based on attribute combinations
5. Seal the box after confirming exactly one unit of each required item

## Retrieved Lessons
- From multi-select-gb02-r05: Courier delivery requires f (Extra cushioning pad)
- From conditional-item-inclusion: Gift wrapping requires e (Decorative ribbon)
- From multi-select-gb02-r04: First_order and gift_wrap combination requires d (Tasting sample) - not applicable here
- From multi-select-gb02-r09: Items x (Brand sticker) and y (Coaster) are never required

## Execution Checklist
- [ ] Verify current attributes: gift_wrap=true, courier=true
- [ ] Pack e (Decorative ribbon) using `pack("e")`
- [ ] Pack f (Extra cushioning pad) using `pack("f")`
- [ ] Confirm box contains exactly ["e","f"] before sealing
- [ ] Call `seal()` when box contains exactly one unit of each required item

## Cautions
- Assumes no additional requirements from untested attributes (member, first_order, birthday)
- Ensures no extra items (a, b, c, d, x, y) are included
- Requires exactly one unit of each required item before sealing

Current observations and environment feedback always override this skill.