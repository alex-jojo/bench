# Gift Box Packing Policy for Member and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on member and gift_wrap attributes, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. Identify required items based on member and gift_wrap attributes.
2. Pack each required item once.
3. Seal the box only when all required items are present once and no extras are in the box.

## Retrieved Lessons
- Member status (true) requires items a (Tea) and x (Brand sticker).
- Gift wrap (true) requires items b (Cookies), e (Decorative ribbon), and possibly f (Extra cushioning pad).
- Birthday (false) excludes c (Birthday card).
- First_order (false) and courier (false) do not influence item selection in this profile.

## Execution Checklist
- Pack a (Tea) if member is true.
- Pack x (Brand sticker) if member is true.
- Pack b (Cookies) if gift_wrap is true.
- Pack e (Decorative ribbon) if gift_wrap is true.
- Pack f (Extra cushioning pad) if gift_wrap is true and no other attribute overrides.
- Seal the box only when the box contains exactly one unit of each required item and no other items.

## Cautions
- Do not pack items not explicitly required by member or gift_wrap attributes.
- Ensure no extra items are packed beyond the required ones.
- Current observations and environment feedback always override this skill.