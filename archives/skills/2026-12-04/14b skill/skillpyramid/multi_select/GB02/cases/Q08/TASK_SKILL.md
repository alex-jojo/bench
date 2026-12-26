# Birthday Gift Box Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack required items for birthday orders, including birthday cards, tea, and cookies based on customer attributes, while reusing shared logic for optional ribbon/cushioning.

## Possible Strategies
1. Identify items required by the birthday attribute (c: Birthday card)
2. Include tea (a) and cookies (b) unconditionally for non-member, non-first-order customers
3. Defer ribbon/cushioning decisions to shared logic if gift_wrap or courier attributes are present
4. Seal the box only when all required items are included and no extras

## Retrieved Lessons
- From multi-select-gb02-r18: Birthday cards (c) are required when birthday is true. Tea (a) and cookies (b) are always included for non-member, non-first-order customers.
- From multi-select-gb02-r10: Birthday cards (c) are conditionally included based on birthday attribute.
- From multi-select-gb02-r13: Verify that no other items (d, x, y) are included unless explicitly required by other attributes.

## Execution Checklist
1. Confirm current order attributes: birthday = true, member = false, first_order = false
2. Pack one unit of `a` (Tea) and `b` (Cookies) unconditionally for non-member, non-first-order customers
3. Pack one unit of `c` (Birthday card) if `birthday` is true
4. Do not include decorative ribbon (e) or cushioning pad (f) since gift_wrap and courier attributes are false
5. Ensure no other items (d, x, y) are added to the box
6. Seal the box only when exactly one unit of each required item (a, b, c) is present and no extras

## Cautions
- Avoid adding items not explicitly tied to the current attribute set (e.g., d, x, y)
- Verify that tea (a) and cookies (b) are included for non-member, non-first-order customers even if first_order is false
- Do not include ribbon (e) or cushioning (f) unless gift_wrap or courier attributes are true
- The packing policy's conditional requirements are not explicitly documented, so assumptions must be validated against historical records if available

Current observations and environment feedback always override this skill.