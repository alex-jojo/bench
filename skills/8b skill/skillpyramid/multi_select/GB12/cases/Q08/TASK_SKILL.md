# Gift Box Attribute Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes like courier delivery, first-time purchase, and gift wrapping requirements.

## Possible Strategies
1. Apply attribute-based inclusion rules from the gift-box-packing-rules skill
2. Verify each item's inclusion conditions against the current order profile
3. Ensure exactly one unit of each required item is packed
4. Seal the box only when all required items are present and no extras exist

## Retrieved Lessons
- Always include 'f' (Extra cushioning pad) for courier deliveries
- Include 'x' (Brand sticker) and 'y' (Coaster) for first-time orders
- Add 'a' (Tea) and 'b' (Cookies) for first-time orders
- Include 'd' (Tasting sample) and 'e' (Decorative ribbon) for gift wrapping
- Exclude 'c' (Birthday card) when birthday is false

## Execution Checklist
- Check if courier is true → pack 'f'
- Check if first_order is true → pack 'x', 'y', 'a', 'b'
- Check if gift_wrap is true → pack 'd', 'e'
- Verify birthday is false → skip 'c'
- Confirm no other items are added to the box
- Call seal() only when the box contains exactly: a, b, d, e, f, x, y

## Cautions
- Do not assume items are required based on name alone
- Verify attribute interactions (e.g., first_order affects multiple items)
- Ensure no extra items are added beyond the required list
- Account for fixed policy constraints (e.g., 'f' is always required for courier)

Current observations and environment feedback always override this skill.