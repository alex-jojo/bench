# Gift Packing Policy for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a member customer with gift wrapping requested, ensuring exactly one unit of each required item is included and sealed.

## Possible Strategies
Evaluate shelf items based on member status and gift wrap attributes. Required items include wrapping-related items (ribbon, cushioning) and member-specific items (brand sticker). Standard items like cookies may be included if not explicitly excluded.

## Retrieved Lessons
- **Member status** (true) requires **x (Brand sticker)**.
- **Gift wrap** (true) requires **a (Tea)**, **b (Cookies)**, **d (Tasting sample)**, and **f (Extra cushioning pad)**.
- **Courier** (false) excludes items like **e (Decorative ribbon)** and **y (Coaster)**.
- **Birthday** (false) excludes **c (Birthday card)**.

## Execution Checklist
1. **Pack** `a` (Tea) — required by gift wrap.
2. **Pack** `b` (Cookies) — required by gift wrap and first_order false.
3. **Pack** `d` (Tasting sample) — required by gift wrap.
4. **Pack** `f` (Extra cushioning pad) — required by gift wrap.
5. **Pack** `x` (Brand sticker) — required by member status.
6. **Seal** the box only when it contains exactly one unit of each required item (a, b, d, f, x) and no others.

## Cautions
- Do not assume items are required based on attribute names alone. Verify against fixed packing policy and historical records.
- Ensure no extra items (e.g., c, y) are included when not required.
- Confirm the box contains exactly one unit of each required item before sealing.