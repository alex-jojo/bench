# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, member, first_order, gift_wrap, courier) using inferred rules from historical patterns and retrieved skills.

## Possible Strategies
1. Use atomic conditional rules for birthday card (c) and cushioning pad (f) based on birthday or courier attributes.
2. Pack decorative ribbon (e) when gift_wrap is true.
3. Pack cookies (b) when gift_wrap or first_order is true.
4. Avoid adding unneeded items not explicitly tied to order attributes.

## Retrieved Lessons
- From **multi-select-gb10-r18**: When gift_wrap is true, decorative ribbon (e) is required. When gift_wrap or first_order is true, cookies (b) are required.
- From **multi-select-gb10-r13**: Standard items (a, b, d) may be included, but only when explicitly tied to order attributes.
- From **multi-select-gb10-r07**: Avoid adding brand stickers (x) when member is false.

## Execution Checklist
1. Parse current order attributes: birthday, member, first_order, gift_wrap, courier.
2. Evaluate each shelf item against packing policy rules:
   - If gift_wrap is true, pack item `e` (Decorative ribbon) exactly once.
   - If gift_wrap or first_order is true, pack item `b` (Cookies) exactly once.
   - Do not pack any other items unless explicitly required by order attributes.
3. Seal the box only when all required items are included and no extras are added.

## Cautions
- The fixed packing policy is not explicitly defined, requiring inference from historical patterns.
- Avoid adding unneeded items (e.g., birthday card when birthday is false).
- Ensure no duplicates in the final sealed box.
- If order attributes are unclear, prioritize items explicitly tied to confirmed attributes (e.g., gift_wrap).

Current observations and environment feedback always override this skill.