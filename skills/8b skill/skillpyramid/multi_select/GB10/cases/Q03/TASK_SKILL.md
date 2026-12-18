# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing based on order attributes and fixed policy, then pack and seal the box.

## Possible Strategies
1. Analyze order attributes (birthday, first_order, member, gift_wrap, courier)
2. Apply policy rules to identify required items from the shelf
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included and no extras are present

## Retrieved Lessons
- **multi-select-gb10-r15**: For first_order=true, member=true, gift_wrap=false profiles, pack a (Tea), b (Cookies), and d (Tasting sample)
- **pack-a-b-f-for-gift-wrap**: Standard items for gift wrapping scenarios (but not applicable here as gift_wrap=false)
- **multi-select-gb10-r01**: Birthday orders require special items, but only when gift_wrap=true (not applicable here)

## Execution Checklist
1. **Check order attributes**: birthday=true, first_order=true, member=true, gift_wrap=false, courier=false
2. **Pack required items**:
   - Pack `a` (Tea) - Required for first_order=true and member=true
   - Pack `b` (Cookies) - Required for first_order=true and member=true
   - Pack `d` (Tasting sample) - Required for first_order=true and member=true when gift_wrap=false
3. **Verify no extras**: Ensure only a, b, and d are in the box
4. **Seal the box** after confirming exactly a, b, and d are included

## Cautions
- **Gift_wrap=false** overrides requirements for items like c (Birthday card) and e (Decorative ribbon)
- **Birthday=true** does not automatically require special items when gift_wrap=false
- **Avoid packing** x (Brand sticker) or y (Coaster) unless explicitly required by other attributes
- **Confirm** the box contains exactly one unit of each required item before sealing

Current observations and environment feedback always override this skill.