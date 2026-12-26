# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes (birthday, courier, gift_wrap, first_order), ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use conditional-item-inclusion logic to determine required items based on order attributes
2. Pack each required item exactly once
3. Seal the box only when all required items are included with no extras

## Retrieved Lessons
- conditional-item-inclusion: Determines item inclusion based on order attributes (birthday → c, courier → f, gift_wrap → e, first_order → a+b)
- multi-select-gb10-r13: Implements gift box packing with conditional item inclusion
- multi-select-gb10-r14: Uses conditional logic for item selection in gift boxes
- multi-select-gb10-r16: Incorporates member status into packing decisions (though not explicitly required here)

## Execution Checklist
1. Verify order attributes: birthday=true, courier=true, gift_wrap=false, first_order=false
2. Apply inclusion rules:
   - Include item c (Birthday card) for birthday=true
   - Include item f (Extra cushioning pad) for courier=true
   - Exclude e (no gift_wrap), a/b (no first_order), and other items (d/x/y)
3. Pack items c and f using pack(item)
4. Confirm box contains exactly [c, f] with no duplicates or extras
5. Call seal() when all required items are included

## Cautions
- Do not assume items are required based on name matching attributes (e.g., "member" does not directly correspond to any item)
- Strictly follow conditional inclusion rules; do not add items not explicitly required
- Verify all items against current order profile before packing
- Member status is not part of the current inclusion rules but may affect other unobserved attributes

Current observations and environment feedback always override this skill.