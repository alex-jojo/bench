# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes (birthday, first_order, gift_wrap), ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use the conditional-item-inclusion policy to determine required items based on order attributes.
2. Pack each required item exactly once using the `pack(item)` command.
3. Seal the box only after all required items are included and no extraneous items are present.

## Retrieved Lessons
- **conditional-item-inclusion**: Provides the foundation for determining item inclusion based on order attributes (e.g., birthday → Birthday card, first_order → Tea and Cookies, gift_wrap → Decorative ribbon).
- **multi-select-gb10-r13**: Demonstrates the workflow of using conditional inclusion rules to select items and then sealing the box.
- **multi-select-gb10-r14**: Emphasizes strict adherence to the conditional-item-inclusion output to avoid including unneeded items like Tasting sample, Brand sticker, or Coaster.

## Execution Checklist
1. Confirm order attributes: birthday=true, first_order=true, gift_wrap=true.
2. Apply conditional-item-inclusion rules:
   - Include `a` (Tea) and `b` (Cookies) due to first_order=true.
   - Include `c` (Birthday card) due to birthday=true.
   - Include `e` (Decorative ribbon) due to gift_wrap=true.
3. Exclude all other items (d, f, x, y) as they are not required by current attributes.
4. Use `pack(item)` for each required item (a, b, c, e).
5. Call `seal()` only after all required items are packed and no duplicates or extraneous items are present.

## Cautions
- Do not assume item relevance based on names (e.g., "Birthday card" may not always be required).
- Strictly follow the store's fixed packing policy, which may not align with intuitive expectations.
- Verify each item's inclusion rules independently; do not add items not explicitly required by the conditional rules.

Current observations and environment feedback always override this skill.