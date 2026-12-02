# Gift Box Packing Policy Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with courier delivery, gift wrap, and member status, then seal the box.

## Possible Strategies
1. Evaluate order attributes: courier (true), gift_wrap (true), member (true), first_order (false), birthday (false).
2. Apply the fixed packing policy to determine required items:
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true.
   - **x (Brand sticker)**: Required when `courier` is true.
   - **d (Tasting sample)**: Required when `courier` is true.
   - **a (Tea), b (Cookies)**: Not required (first_order is false).
   - **c (Birthday card)**: Not required (birthday is false).
   - **f (Extra cushioning pad)**: Not required (first_order is false).
   - **y (Coaster)**: Never required.

## Retrieved Lessons
- **e (ribbon)** is required for gift_wrap (true).
- **x (brand sticker)** is required for courier (true).
- **d (tasting sample)** is required for courier (true).
- **a, b, c, f, y** are excluded based on attribute conditions.

## Execution Checklist
1. Pack `e` (Decorative ribbon) using `pack("e")`.
2. Pack `x` (Brand sticker) using `pack("x")`.
3. Pack `d` (Tasting sample) using `pack("d")`.
4. Confirm the box contains exactly one unit of `e`, `x`, and `d`.
5. Seal the box using `seal()` when the box meets the criteria.

## Cautions
- Only pack items explicitly required by the policy.
- Avoid extra copies or unneeded items (e.g., `a`, `b`, `c`, `f`, `y`).
- Ensure the box is sealed only when it contains exactly one unit of each required item.
- The current profile (courier, gift_wrap, member) does not require `a`, `b`, or `f`.
- The policy applies to all order profiles, but this specific case uses courier and gift_wrap as required conditions.