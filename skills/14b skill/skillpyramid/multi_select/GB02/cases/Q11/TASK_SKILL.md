# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on the order's attributes (courier, gift_wrap, member, birthday, first_order) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. **Attribute-based inclusion**: Evaluate each item against the order's attributes using evidence from historical attempts.
2. **Exclusion of unneeded items**: Avoid items that have been shown to cause task failure (e.g., y (Coaster) in R10).
3. **Sealing condition**: Seal only when the box contains exactly one unit of every required item and no other items.

## Retrieved Lessons
- **multi-select-gb02-r10**: Confirmed that **f (Extra cushioning pad)** is required when `courier` is true. Also showed that **y (Coaster)** is never required.
- **multi-select-gb02-r06**: Indicated that **a (Tea)**, **b (Cookies)**, and **f (Extra cushioning pad)** are required under certain conditions, but **x (Brand sticker)** is unneeded.
- **multi-select-gb02-r12**: Clarified that **a (Tea)** and **b (Cookies)** are only required when `first_order` is true. Since `first_order` is false in this case, they are not required.
- **multi-select-gb02-r08**: Highlighted that **c (Birthday card)** is required only when `birthday` is true, which is false here.

## Execution Checklist
1. **Evaluate courier**: If `courier` is true, pack **f (Extra cushioning pad)**.
2. **Evaluate first_order**: If `first_order` is true, pack **a (Tea)** and **b (Cookies)**. (Not required here.)
3. **Evaluate birthday**: If `birthday` is true, pack **c (Birthday card)**. (Not required here.)
4. **Avoid unneeded items**: Do not pack **y (Coaster)** or **x (Brand sticker)**, as they are never required.
5. **Seal the box**: Only after packing exactly one unit of every required item (in this case, **f**).

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" is not required when `birthday` is false).
- Avoid adding extra copies or unneeded items, as they invalidate the task.
- If no definitive rule exists for an item, exclude it unless explicitly required by the order's attributes.

Current observations and environment feedback always override this skill.