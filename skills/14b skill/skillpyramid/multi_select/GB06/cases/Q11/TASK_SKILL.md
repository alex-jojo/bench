# Gift Box Packing Policy (Profile-14)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to conditional rules involving membership, gift wrapping, and courier delivery, with specialized handling for first-time customer orders.

## Possible Strategies
Evaluate each shelf item against up to two order attributes (courier, gift_wrap, member, first_order, birthday) to determine inclusion. Pack exactly one unit of each required item before sealing.

## Retrieved Lessons
- **multi-select-gb06-r13**: When gift_wrap is true, include decorative ribbon (e). When member is true, include brand sticker (x).
- **multi-select-gb06-r18**: When member is true, include brand sticker (x). When gift_wrap is true, include decorative ribbon (e).
- **multi-select-gb06-r15**: When first_order is false, include tea (a) and cookies (b).

## Execution Checklist
1. Confirm order attributes: member: true, gift_wrap: true, courier: true, first_order: false, birthday: false.
2. Pack **a (Tea)** and **b (Cookies)** because first_order is false (per multi-select-gb06-r15).
3. Pack **e (Decorative ribbon)** because gift_wrap is true (per multi-select-gb06-r13 and r18).
4. Pack **x (Brand sticker)** because member is true (per multi-select-gb06-r13 and r18).
5. Do not pack **c (Birthday card)**, **d (Tasting sample)**, **f (Extra cushioning pad)**, or **y (Coaster)** as they are not required by current attributes.
6. Seal the box only when it contains exactly one unit each of **a, b, e, x** and no other items.

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" is not required when birthday: false).
- Verify attribute combinations explicitly (e.g., courier: true does not automatically require f).
- Avoid adding items not explicitly required by the policy (e.g., y is not required).

Current observations and environment feedback always override this skill.