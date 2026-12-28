# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, first_order, gift_wrap) and seal the box when complete.

## Possible Strategies
1. **Evaluate Attributes**: Check the truth values of `birthday`, `first_order`, and `gift_wrap`.
2. **Apply Rules**:
   - **Birthday**: Include `c` (Birthday card) only if `birthday` is true.
   - **First Order**: Include `a` (Tea), `b` (Cookies), and `f` (Extra cushioning pad) if `first_order` is true.
   - **Gift Wrap**: Include `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Seal Box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **Attribute-Driven Selection**: Items are required based on attribute values, not names (e.g., `gift_wrap` true → pack `e`).
- **First Order + Gift Wrap**: Pack `a`, `b`, `e`, and `f` when both attributes are true.
- **Birthday Card**: Required only when `birthday` is true.

## Execution Checklist
1. **Check Attributes**:
   - `birthday` is true → pack `c`.
   - `first_order` is true → pack `a`, `b`, `f`.
   - `gift_wrap` is true → pack `e`.
2. **Pack Items**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("c")`
   - Call `pack("e")`
   - Call `pack("f")`
3. **Seal Box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- **No Extra Items**: Do not include items like `d` (Tasting sample) or `x` (Brand sticker) unless explicitly required by attributes.
- **Attribute-First Logic**: Packing decisions are strictly based on attribute values, not names.
- **Exact Matching**: The sealed box must contain exactly one unit of each required item, no more or less.
- **Unresolved Uncertainty**: Items like `d` (Tasting sample) may be included in some cases but are not required by the current attributes.

Current observations and environment feedback always override this skill.