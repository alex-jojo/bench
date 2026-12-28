# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (first_order, courier, gift_wrap) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Identify required items based on order attributes:
   - **first_order** (true) → pack **a (Tea)** and **b (Cookies)**.
   - **courier** (true) → pack **d (Tasting sample)** and **f (Extra cushioning pad)**.
   - **gift_wrap** (true) → pack **d (Tasting sample)** and **e (Decorative ribbon)**.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **multi-select-gb12-r15**: Courier true → pack d and f; gift_wrap true → pack d.
- **multi-select-gb12-r17**: Gift_wrap true → pack e.
- **multi-select-gb12-r02**: first_order true → pack a and b.
- **multi-select-gb12-r03**: courier true → pack d and f; first_order true → pack a and b.

## Execution Checklist
1. Check order attributes: `first_order` is true, `courier` is true, `gift_wrap` is true.
2. Pack **a (Tea)** and **b (Cookies)** for `first_order`.
3. Pack **d (Tasting sample)** and **f (Extra cushioning pad)** for `courier`.
4. Pack **e (Decorative ribbon)** for `gift_wrap`.
5. Confirm box contains exactly one unit of **a, b, d, e, f**.
6. Seal the box when all required items are packed once.

## Cautions
- Ensure no extra items (e.g., c, x, y) are packed beyond required ones.
- Items are required based on at most two attributes (e.g., d is required by both courier and gift_wrap).
- Current observations and environment feedback always override this skill.