# Gift Packing Skill for First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order purchase, following the store's fixed packing policy.

## Possible Strategies
Evaluate each shelf item based on order attributes (first_order=true, birthday=false, gift_wrap=false). Required items are determined by the store's fixed policy and the customer's profile.

## Retrieved Lessons
- **multi-select-gb03-r18**: Pack items based on order attributes like first_order, member, courier, and birthday.
- **multi-select-gb03-r11**: Profile-specific packing for first_order, gift_wrap, and courier.
- **multi-select-gb03-r06**: First-order considerations with birthday and courier delivery.

## Execution Checklist
1. **Pack** item `a` (Tea) if first_order is true and member is true. (Member is false, so not required.)
2. **Pack** item `b` (Cookies) if first_order is true. (Required based on profile.)
3. **Pack** item `x` (Brand sticker) if first_order is true. (Required based on profile.)
4. **Seal** the box only when it contains exactly one unit of each required item (a, b, x) and no others.

## Cautions
- Do not assume items are required based on attribute names. Verify each item against the fixed policy.
- Ensure no extra items are added beyond required conditions.
- Current observations and environment feedback always override this skill.