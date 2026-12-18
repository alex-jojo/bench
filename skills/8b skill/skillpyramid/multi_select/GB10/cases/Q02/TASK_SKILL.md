# Gift Box Packing for Birthday and First-Order Profiles

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday order with first-time purchase attributes and seal the box.

## Possible Strategies
1. **Identify required items** based on `birthday: true` and `first_order: true` attributes.
2. **Pack** the required items using the `pack(item)` tool.
3. **Seal** the box only after confirming the box contains exactly the required items.

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true (from `multi-select-gb10-r01`).
- **Tea (a)** and **Cookies (b)** are always required (from `multi-select-gb10-r19`).
- **Gift wrapping (f)** and **decorative ribbon (e)** are not required since `gift_wrap` is false.
- **Tasting sample (d)** and **coaster (y)** are not required based on observed profiles.
- **Brand sticker (x)** is not required in this profile.

## Execution Checklist
- **Check** if `birthday` is true → Include **c (Birthday card)**.
- **Always include** **a (Tea)** and **b (Cookies)**.
- **Avoid** packing **d (Tasting sample)**, **e (Decorative ribbon)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, or **y (Coaster)** unless explicitly required by other attributes.
- **Call seal()** only after confirming the box contains exactly **a**, **b**, and **c** with no extras.

## Cautions
- **Do not include** items not explicitly required by the observed attributes (e.g., `member`, `courier`).
- **Avoid** packing **f** or **e** since `gift_wrap` is false.
- **Double-check** that no unneeded items (e.g., **y**) are included, as they may reduce task success.
- **Reserve one call** to seal the box after confirming all required items are packed exactly once.

Current observations and environment feedback always override this skill.