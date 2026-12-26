# Gift Packing for Courier, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a courier delivery first-order with gift wrap, ensuring the box contains only the necessary items and is sealed correctly.

## Possible Strategies
1. **Identify required items** based on the order attributes: `courier: true`, `first_order: true`, and `gift_wrap: true`.
2. **Pack each required item once** using the `pack(item)` tool.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **e (Decorative ribbon)** is required when `gift_wrap` is true (for wrapping the gift).
- **x (Brand sticker)** is required when `courier` is true (for courier delivery).
- **f (Extra cushioning pad)** is required when `first_order` is true (for first-time customers).
- **a (Tea)**, **b (Cookies)**, **c (Birthday card)**, **d (Tasting sample)**, and **y (Coaster)** are **never required** in this profile due to attribute mismatches or exclusion rules.

## Execution Checklist
- **Check attributes**: Confirm `courier: true`, `first_order: true`, and `gift_wrap: true`.
- **Pack e (Decorative ribbon)**: Use `pack("e")` to add one unit.
- **Pack x (Brand sticker)**: Use `pack("x")` to add one unit.
- **Pack f (Extra cushioning pad)**: Use `pack("f")` to add one unit.
- **Verify box contents**: Ensure the box contains exactly one unit of `e`, `x`, and `f` and no other items.
- **Seal the box**: Call `seal()` only after confirming the box meets the criteria.

## Cautions
- **Do not pack extra items**: Only include `e`, `x`, and `f` as they are explicitly required by the attributes.
- **Avoid premature sealing**: Ensure all required items are packed once before sealing.
- **No item removal**: Once packed, items cannot be removed. Double-check the box before sealing.
- **Attribute dependency**: If attributes change (e.g., `first_order` becomes false), the required items may differ. Adjust packing accordingly.

Current observations and environment feedback always override this skill.