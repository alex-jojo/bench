# Gift Box Policy Encoder

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes (birthday, courier, first_order, gift_wrap, member)

## Possible Strategies
1. Use atomic rules for birthday/courier conditions
2. Apply profile-specific rules for gift_wrap, first_order, and member status
3. Validate item inclusion against store policy constraints

## Retrieved Lessons
- **multi-select-gb10-r01**: Birthday card (c) is always required when birthday is true; cushioning pad (f) is required when courier is true
- **multi-select-gb10-r18**: Gift wrap (gift_wrap) requires decorative ribbon (e); first_order requires tasting sample (d); gift_wrap or first_order requires cookies (b)
- **multi-select-gb10-r10**: Confirms gift_wrap triggers tea (a) and cookies (b), but these are not confirmed as required in this profile

## Execution Checklist
1. Check if birthday is true → pack item c (Birthday card)
2. Check if courier is true → pack item f (Extra cushioning pad)
3. Check if gift_wrap is true → pack item e (Decorative ribbon)
4. Check if first_order is true → pack item d (Tasting sample)
5. Check if gift_wrap or first_order is true → pack item b (Cookies)
6. Verify no other items are required by the current profile attributes
7. Seal the box when exactly one unit of each required item is present

## Cautions
- Avoid packing items not explicitly required by the profile attributes
- Ensure single units per required item
- Do not assume membership status (member) affects item selection
- Follow fixed policy rules strictly; do not infer new rules from single examples

Current observations and environment feedback always override this skill.