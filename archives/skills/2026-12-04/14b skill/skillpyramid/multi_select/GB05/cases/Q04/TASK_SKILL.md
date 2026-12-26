# Gift Box Packing for First-Time Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers (first_order: true) using conditional logic for standard gift items and profile-specific rules.

## Possible Strategies
1. Evaluate order attributes (first_order, birthday, gift_wrap, member, courier)
2. Apply profile-specific rules for first_order customers
3. Use conditional-gift-item-inclusion for standard items (c, e, f)
4. Pack exactly one unit of each required item
5. Seal the box only when all required items are present

## Retrieved Lessons
- From multi-select-gb05-r15: First-time customers (first_order: true) with non-birthday orders require items a, b, d when member: true. However, member: false in this case.
- From multi-select-gb05-r05: First-time customers require item d (Tasting sample) regardless of other attributes.
- From multi-select-gb05-r13: When gift_wrap and first_order are both true, item d is required. This rule extends to first_order: true even when gift_wrap is false.

## Execution Checklist
1. Confirm order attributes: first_order: true, birthday: false, gift_wrap: false, member: false, courier: false
2. Pack item d (Tasting sample) as required for first_order: true
3. Evaluate conditional-gift-item-inclusion for standard items (c, e, f):
   - Birthday: false → exclude c (Birthday card)
   - Gift_wrap: false → exclude e (Decorative ribbon)
   - Courier: false → exclude f (Extra cushioning pad)
4. Avoid packing unneeded items (a, b, x, y) based on current profile
5. Seal the box when exactly one unit of required item d is present

## Cautions
- Do not pack items a (Tea) or b (Cookies) unless gift_wrap: true
- Do not include brand stickers (x) or coasters (y) for non-member first-time orders
- Verify that no extra items are packed before sealing
- Always check that exactly one unit of required item is present

Current observations and environment feedback always override this skill.