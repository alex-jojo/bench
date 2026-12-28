# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (member, gift_wrap) and seal the box. The box must contain only required items with no extras.

## Possible Strategies
1. Evaluate order attributes: `gift_wrap` (true), `member` (true), `birthday` (false), `courier` (false), `first_order` (false).
2. Apply attribute-based rules:
   - `gift_wrap` true → pack `a`, `b`, `d`, `e`.
   - `member` true → pack `x`.
3. Confirm no other items are required (e.g., `c` only when `birthday` is true, `f` only when `courier` is true, `y` never required).

## Retrieved Lessons
- **"gift-packing-based-on-order-attributes"**: Attribute-driven packing logic.
- **"multi-select-gb05-r05"**: `gift_wrap` requires `a`, `b`, `d`, `e`; `member` requires `x`.
- **"multi-select-gb05-r08"**: `gift_wrap` requires wrapping-related items (`a`, `b`, `d`, `e`).

## Execution Checklist
1. **Pack `a` (Tea)**: Required by `gift_wrap` true.
2. **Pack `b` (Cookies)**: Required by `gift_wrap` true.
3. **Pack `d` (Tasting sample)**: Required by `gift_wrap` true.
4. **Pack `e` (Decorative ribbon)**: Required by `gift_wrap` true.
5. **Pack `x` (Brand sticker)**: Required by `member` true.
6. **Seal** the box after confirming it contains exactly one unit of each required item (`a`, `b`, `d`, `e`, `x`) and no extras.

## Cautions
- **No extra items**: Do not pack `c` (Birthday card), `f` (Extra cushioning pad), or `y` (Coaster) as they are not required.
- **Exact quantities**: Each required item must be packed exactly once.
- **Sealing**: Only call `seal()` when the box contains exactly the required items with no duplicates or missing items.
- **Unresolved uncertainty**: `x` (Brand sticker) is required by `member` true, but its inclusion may depend on unobserved policies. Follow attribute rules strictly.