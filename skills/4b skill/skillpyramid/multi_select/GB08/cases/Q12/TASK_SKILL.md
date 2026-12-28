# Attribute-Driven Gift Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box.

## Possible Strategies
1. Evaluate each shelf item against the order attributes (birthday, courier, first_order, gift_wrap).
2. Pack items required by up to two attributes.
3. Seal the box only after confirming exactly one unit of each required item and no extras.

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true.
- **Tasting sample (d)** is required when `courier` is true.
- **Decorative ribbon (e)** is required when `gift_wrap` is true.
- **Extra cushioning pad (f)** is required when `courier` is true.
- **Tea (a)** and **Cookies (b)** are required when `first_order` is true.
- **Coaster (y)** is required when `courier` is true.

## Execution Checklist
1. **Pack** `a` (Tea) for `first_order: true`.
2. **Pack** `b` (Cookies) for `first_order: true`.
3. **Pack** `c` (Birthday card) for `birthday: true`.
4. **Pack** `d` (Tasting sample) for `courier: true`.
5. **Pack** `e` (Decorative ribbon) for `gift_wrap: true`.
6. **Pack** `f` (Extra cushioning pad) for `courier: true`.
7. **Pack** `y` (Coaster) for `courier: true`.
8. **Seal** the box after confirming exactly one unit of each required item and no extras.

## Cautions
- Policy may differ from expectations; verify against fixed rules.
- Ensure no extra items are packed.
- Only seal when the box contains exactly one unit of each required item.