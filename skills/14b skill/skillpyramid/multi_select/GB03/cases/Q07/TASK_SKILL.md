# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by the current order's attributes (birthday, gift_wrap, member, first_order, courier) using conditional logic, then seal the box with exactly one unit of each required item.

## Possible Strategies
1. Use conditional-item-inclusion logic to determine required items based on order attributes
2. Check for profile-specific rules that override general conditions
3. Verify that no items are included unless explicitly required by the packing policy

## Retrieved Lessons
- conditional-item-inclusion: Items c (Birthday card) are included when birthday is true, e (Decorative ribbon) when gift_wrap is true, and f (Extra cushioning pad) when courier is true
- multi-select-gb03-r20: Items a, b, d are included when member and first_order are both true
- multi-select-gb03-r09: Items a and b are included by default for Profile-09, but this profile has first_order: false

## Execution Checklist
1. Check if birthday is true → include item c (Birthday card)
2. Check if gift_wrap is true → include item e (Decorative ribbon)
3. Check if courier is true → include item f (Extra cushioning pad)
4. Check if member and first_order are both true → include items a (Tea), b (Cookies), d (Tasting sample)
5. Do not include any other items unless explicitly required by order attributes
6. Seal the box only when exactly one unit of each required item is present and no unneeded items are included

## Cautions
- Do not assume items are required based on name matching attributes (e.g., "Birthday card" doesn't automatically mean birthday is true)
- The packing policy may have non-intuitive rules that differ from everyday expectations
- Always verify item inclusion criteria independently rather than relying on attribute name matches
- When first_order is false, profile-specific rules that depend on it (like a, b, d inclusion) are not triggered

Current observations and environment feedback always override this skill.