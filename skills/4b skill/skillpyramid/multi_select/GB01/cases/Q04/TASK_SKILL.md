# Gift Box Packing for First Order Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a first-order member with no birthday or gift wrap, and seal the box.

## Possible Strategies
1. Identify required items based on member status and first_order attributes.
2. Pack each required item once.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **member: true** and **first_order: true** require **a (Tea)**, **b (Cookies)**, **f (Extra cushioning pad)**, and **x (Brand sticker)**.
- **Courier: false** excludes **d (Tasting sample)**, **e (Decorative ribbon)**, and **y (Coaster)**.
- **Birthday: false** and **gift_wrap: false** confirm **c (Birthday card)** is not required.

## Execution Checklist
1. **Pack** `a` (Tea) if `member` is true and `first_order` is true.
2. **Pack** `b` (Cookies) if `first_order` is true.
3. **Pack** `f` (Extra cushioning pad) if `first_order` is true and `member` is true.
4. **Pack** `x` (Brand sticker) if `member` is true.
5. **Seal** the box only after confirming exactly one unit of each required item is present and no others.

## Cautions
- Ignore **courier: false** as it does not require **d (Tasting sample)**.
- Ensure **birthday: false** and **gift_wrap: false** confirm **c** and **e/y** are not required.
- Always verify the sealed box contains exactly one unit of each required item.