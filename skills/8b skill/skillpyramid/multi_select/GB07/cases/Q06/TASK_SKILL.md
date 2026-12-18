# Gift Box Conditional Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (gift_wrap and member status) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. **Evaluate Attributes**: Check `gift_wrap` (true) and `member` (true) status.
2. **Apply Conditional Rules**:
   - Include `a` (Tea) and `b` (Cookies) if `member` or `first_order` is true (member is true).
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Always include `f` (Extra cushioning pad) regardless of attributes.
   - Exclude `c` (Birthday card) since `birthday` is false.
   - Exclude `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) as no rules mandate their inclusion.
3. **Pack Items**: Use `pack(item)` for each required item.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items.

## Retrieved Lessons
- **conditional-item-inclusion-policy**: Always include `f` (Extra cushioning pad). Include `a` and `b` if `member` or `first_order` is true. Include `e` if `gift_wrap` is true.
- **multi-select-gb07-r10**: When `gift_wrap` is true and `first_order` is true, include `a` and `b`. Member status may override `first_order` requirements.
- **multi-select-gb07-r18**: Include `a` and `b` if `first_order` is true. Member status may influence inclusion.

## Execution Checklist
- **Check Attributes**: Confirm `gift_wrap` is true and `member` is true.
- **Pack Required Items**:
  - `pack(a)` (Tea) - Required due to `member` status.
  - `pack(b)` (Cookies) - Required due to `member` status.
  - `pack(e)` (Decorative ribbon) - Required due to `gift_wrap` status.
  - `pack(f)` (Extra cushioning pad) - Always required.
- **Verify Box Contents**: Ensure no extra items (e.g., `c`, `d`, `x`, `y`) are included.
- **Seal Box**: Call `seal()` only after confirming exactly one unit of each required item.

## Cautions
- **Avoid Assumptions**: Do not include items without explicit attribute-based rules.
- **Always Include `f`**: Extra cushioning pad is mandatory regardless of attributes.
- **Exclude Unneeded Items**: Do not add `c`, `d`, `x`, or `y` unless explicitly required.
- **Reserve Seal Call**: Seal only after confirming the box contains exactly the required items.

Current observations and environment feedback always override this skill.