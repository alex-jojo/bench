# Gift Box Packing by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, first_order) and seal the box.

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine required items
2. Pack exactly one unit of each required item using `pack(item)`
3. Seal the box when it contains exactly the required items

## Retrieved Lessons
- **Birthday cards (c)**: Required when `birthday` is true (confirmed in R11, R04)
- **Tea (a)**: Required for first-time buyers (`first_order` = true) (R11, R16)
- **Tasting samples (d)**: Required for first-time buyers (`first_order` = true) (R11, R16)
- **Extra cushioning (f)**: Only required for courier delivery (R11, R02), but `courier` is false here
- **Decorative ribbon (e)**: Required for gift wrapping (`gift_wrap` = true), but this is false
- **Brand sticker (x)** and **Coaster (y)**: Not required for this profile

## Execution Checklist
- **Check birthday attribute**: If true, pack `c` (Birthday card)
- **Check first_order attribute**: If true, pack `a` (Tea) and `d` (Tasting sample)
- **Check courier attribute**: If true, pack `f` (Extra cushioning pad) - not needed here
- **Check gift_wrap attribute**: If true, pack `e` (Decorative ribbon) - not needed here
- **Verify no extra items**: Ensure only required items are packed
- **Call seal()**: When box contains exactly the required items (a, c, d)

## Cautions
- Avoid packing items not explicitly required by attributes
- Do not add extra units of required items
- Confirm `first_order` and `birthday` conditions are correctly evaluated
- Watch for attribute overlaps (e.g., `first_order` and `member` both influencing item selection)

Current observations and environment feedback always override this skill.