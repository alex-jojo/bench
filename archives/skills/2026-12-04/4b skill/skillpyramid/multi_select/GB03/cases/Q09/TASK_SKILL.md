# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order member with birthday, courier, and gift wrap, then seal the box.

## Possible Strategies
1. **Identify required items** based on the order attributes: `birthday: true`, `courier: true`, `first_order: true`, `gift_wrap: true`, `member: true`.
2. **Pack** each required item once.
3. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r10**: Requires `a (Tea)`, `b (Cookies)`, `d (Tasting sample)`, and `f (Extra cushioning pad)` when `first_order`, `gift_wrap`, and `courier` are true.
- **multi-select-gb03-r13**: Requires `a (Tea)`, `b (Cookies)`, `c (Birthday card)`, and `e (Decorative ribbon)` when `birthday`, `member`, `first_order`, and `gift_wrap` are true.
- **multi-select-gb03-r20**: Requires `a (Tea)` and `b (Cookies)` when `first_order` and `member` are true.

## Execution Checklist
1. **Pack** `a` (Tea) if `first_order` and `member` are true.
2. **Pack** `b` (Cookies) if `first_order` and `member` are true, or if `gift_wrap` is true.
3. **Pack** `c` (Birthday card) if `birthday` is true.
4. **Pack** `d` (Tasting sample) if `courier` is true.
5. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
6. **Pack** `f` (Extra cushioning pad) if `courier` is true.
7. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Avoid packing items not explicitly required by the attributes (e.g., `x` and `y` are unneeded in this profile).
- Ensure no extra items are added beyond the required ones.
- Verify that the packing order does not affect the final count of required items.
- Current observations and environment feedback always override this skill.