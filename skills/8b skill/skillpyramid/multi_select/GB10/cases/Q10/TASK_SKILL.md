# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box following the store's fixed policy.

## Possible Strategies
1. **Identify required items** based on `birthday`, `courier`, and `member` attributes
2. **Pack one unit** of each required item using `pack(item)` tool
3. **Seal the box** with `seal()` tool after confirming exact requirements

## Retrieved Lessons
- **Birthday card (c)** is required when `birthday` is true (confirmed in multiple trajectories)
- **Brand sticker (x)** is required when `courier` is true (observed in R01 and R03)
- **Gift wrap items (a, b, d, e, f)** are only required when `gift_wrap` is true (not applicable here)
- **Member benefits** do not influence item requirements in this profile

## Execution Checklist
- **Check** if `birthday` is true → pack `c` (Birthday card)
- **Check** if `courier` is true → pack `x` (Brand sticker)
- **Verify** no other items are present in the box
- **Call seal()` only when** the box contains exactly the required items

## Cautions
- Do not include items when their conditions are not met (e.g., `gift_wrap` is false)
- Verify birthday-specific items even without gift wrapping
- Member benefits may require additional items in other profiles
- Avoid packing unneeded items to prevent incorrect final boxes

Current observations and environment feedback always override this skill.