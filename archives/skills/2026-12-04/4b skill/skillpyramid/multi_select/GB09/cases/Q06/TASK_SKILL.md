# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the fixed packing policy to pack exactly one unit of each required shelf item based on order attributes (member, gift_wrap, etc.) and seal the box when complete.

## Possible Strategies
1. Identify required items using order attributes:
   - **Gift wrap (true)**: Require `e` (Decorative ribbon), `x` (Brand sticker), `y` (Coaster)
   - **Member (true)**: Require `a` (Tea), `b` (Cookies), `d` (Tasting sample), `x` (Brand sticker)
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Policy links attributes to required items (e.g., gift_wrap → e/x/y, member → a/b/d/x).
- **multi-select-gb09-r02**: Member + first_order → a/b/d; but first_order is false here, so member alone triggers a/b/d/x.
- **multi-select-gb09-r06**: Member status does not directly trigger `x` in some profiles, but policy requires it here.

## Execution Checklist
1. **Check order attributes**: 
   - `gift_wrap` is true → pack `e`, `x`, `y`.
   - `member` is true → pack `a`, `b`, `d`, `x`.
2. **Pack required items**:
   - Call `pack("a")` (Tea)
   - Call `pack("b")` (Cookies)
   - Call `pack("d")` (Tasting sample)
   - Call `pack("e")` (Decorative ribbon)
   - Call `pack("x")` (Brand sticker)
   - Call `pack("y")` (Coaster)
3. **Seal the box**:
   - Confirm box contains exactly one unit of each required item (`a`, `b`, `d`, `e`, `x`, `y`).
   - Call `seal()` only after verification.

## Cautions
- **Fixed policy**: Items are required by at most two attributes (e.g., `x` is required by both gift_wrap and member).
- **Attribute combinations**: Member + gift_wrap → pack `a`, `b`, `d`, `e`, `x`, `y`.
- **No extras**: Avoid packing unneeded items (e.g., `c` for birthday, `f` for courier).
- **Sealing**: Only call `seal()` when the box contains exactly one unit of each required item and no others.
- **Current profile**: Gift wrap and member status are true, but first_order is false, so member alone triggers a/b/d/x.

Current observations and environment feedback always override this skill.