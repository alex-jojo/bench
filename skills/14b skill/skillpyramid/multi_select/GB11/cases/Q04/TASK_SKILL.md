# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to pack based on order attributes (birthday, member, etc.) and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes (birthday, member, etc.)
2. Apply conditional rules for each shelf item based on these attributes
3. Pack one unit of each required item
4. Seal the box only when all required items are present and no unneeded items are included

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides core logic for attribute-based item selection
- **multi-select-gb11-r17**: Suggests items a (Tea) and c (Birthday card) are required when birthday is true
- **multi-select-gb11-r09**: Emphasizes exact unit counts per required item and confirms item c (Birthday card) is required when birthday is true

## Execution Checklist
1. Check order attributes: birthday is true, member is true, first_order is false, gift_wrap is false, courier is false
2. Apply conditional rules:
   - Item a (Tea) is required when birthday is true
   - Item c (Birthday card) is required when birthday is true
   - Other items (b, d, e, f, x, y) are not required based on current attributes
3. Pack items:
   - Call `pack("a")` for Tea
   - Call `pack("c")` for Birthday card
4. Seal the box:
   - Call `seal()` only when exactly one unit of each required item (a and c) is present in the box
   - Ensure no unneeded items (b, d, e, f, x, y) are included

## Cautions
- Do not assume item requirements based on item names alone; verify against policy rules
- Member status (true in this case) may not always trigger additional items
- Ensure no extra copies are packed (only one unit per required item)
- The policy may require items based on combinations of attributes, not just single attributes

Current observations and environment feedback always override this skill.