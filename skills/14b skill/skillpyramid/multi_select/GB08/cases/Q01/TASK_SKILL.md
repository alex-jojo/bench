# Gift-Box Policy Verification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify gift-box packing policy for orders with no active flags (all attributes false)

## Possible Strategies
Evaluate each shelf item against policy criteria using order attributes, then pack and seal the box with exactly required items

## Retrieved Lessons
- Include extra cushioning pad (f) only when courier delivery is requested (from multi-select-gb08-r19 and r09)
- Decorative ribbon (e) is required only when gift wrapping is requested (from r09 and r11)
- Tea (a) and Cookies (b) are required only when member is true or first_order is true (from r19, r20, r03)
- Birthday card (c) is excluded when birthday is false (from r03 and r14)
- Tasting sample (d) is excluded when gift wrapping is true (from r09)

## Execution Checklist
1. Confirm all order attributes are false (birthday: false, member: false, first_order: false, gift_wrap: false, courier: false)
2. Evaluate each shelf item:
   - Exclude a (Tea) since member is false and first_order is false
   - Exclude b (Cookies) since member is false and first_order is false
   - Exclude c (Birthday card) since birthday is false
   - Exclude d (Tasting sample) since gift_wrap is false (no exclusion rule applies but not required)
   - Exclude e (Decorative ribbon) since gift_wrap is false
   - Exclude f (Extra cushioning pad) since courier is false
   - Exclude x (Brand sticker) and y (Coaster) as no attributes link to these items
3. Ensure box contains no items (all required items are excluded based on attributes)
4. Call seal() when box is empty and contains exactly zero items (no required items under current conditions)

## Cautions
- Do not assume item requirements based on name alone; follow policy rules strictly
- Verify all conditions for each item individually
- When no attributes are active, no items are required by the observed packing policy
- Always check for attribute-specific rules before including/excluding items

Current observations and environment feedback always override this skill.