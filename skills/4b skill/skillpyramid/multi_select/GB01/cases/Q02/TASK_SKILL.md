# Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for a birthday and first-order purchase, following the store's fixed packing policy.

## Possible Strategies
- Identify required items based on `birthday: true` and `first_order: true` attributes.
- Include `c (Birthday card)` for birthday, `a (Tea)`, `b (Cookies)`, and `f (Extra cushioning pad)` for first_order.
- Exclude items not explicitly required by the policy (e.g., `d`, `e`, `x`, `y`).

## Retrieved Lessons
- **c (Birthday card)** is required when `birthday` is true.
- **a (Tea)**, **b (Cookies)**, and **f (Extra cushioning pad)** are required when `first_order` is true.
- **e (Decorative ribbon)** is not required in this profile (gift_wrap is false).
- **x (Brand sticker)** is not required (member is false).

## Execution Checklist
1. **Pack** `a` (Tea) if `first_order` is true.
2. **Pack** `b` (Cookies) if `first_order` is true.
3. **Pack** `c` (Birthday card) if `birthday` is true.
4. **Pack** `f` (Extra cushioning pad) if `first_order` is true.
5. **Seal** the box only after confirming exactly one unit of each required item is present.

## Cautions
- Do not include extra items (e.g., `d`, `e`, `x`, `y`) unless explicitly required by the policy.
- Ensure the box contains exactly one unit of each required item before sealing.
- Current observations and environment feedback always override this skill.