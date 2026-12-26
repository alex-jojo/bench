# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, first_order) and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Evaluate each shelf item against order attributes using conditional logic from retrieved skills.
2. Pack one unit of each required item based on attribute combinations.
3. Seal the box only after confirming it contains exactly the required items and no extras.

## Retrieved Lessons
- **Item 'c' (Birthday card):** Required when `birthday` is true (current profile: true).
- **Item 'd' (Tasting sample):** Required when `first_order` is true (current profile: true).
- **Item 'x' (Brand sticker):** Required when `first_order` is true (current profile: true).
- **Items 'a' (Tea), 'b' (Cookies), 'e' (Decorative ribbon), 'f' (Extra cushioning pad), 'y' (Coaster):** Not required under current attribute conditions.

## Execution Checklist
- **Check order attributes:** birthday=true, first_order=true, gift_wrap=false, courier=false, member=false.
- **Pack required items:** 
  - `c` (Birthday card) due to `birthday` being true.
  - `d` (Tasting sample) due to `first_order` being true.
  - `x` (Brand sticker) due to `first_order` being true.
- **Avoid packing unneeded items:** 
  - `a` (Tea) requires `gift_wrap` and `first_order` (both not met).
  - `b` (Cookies) requires `member` (false).
  - `e` (Decorative ribbon) requires `gift_wrap` (false).
  - `f` (Extra cushioning pad) requires `courier` (false).
  - `y` (Coaster) has no confirmed inclusion rule.
- **Seal the box** only after confirming the box contains exactly `c`, `d`, and `x` with no extras.

## Cautions
- Assume attribute combinations may require specific items. Verify each item's inclusion rules against all applicable attributes.
- Do not include items without explicit rules (e.g., `y`).
- Ensure no extra items are packed; the box must contain exactly one unit of every required item.
Current observations and environment feedback always override this skill.