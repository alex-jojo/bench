# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes (birthday, gift_wrap, courier, first_order, member), pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Evaluate order attributes to determine required items using conditional rules from historical data.
2. Pack each required item once, avoiding unneeded items.
3. Seal the box only when all required items are included and no unneeded items are present.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: Provides a framework for evaluating item inclusion based on multiple order attributes. For example, `birthday: true` requires `c` (Birthday card), `gift_wrap: true` requires `e` (Decorative ribbon), and `first_order: true` with `member: false` may require `b` (Cookies).
- **multi-select-gb11-r09**: Confirms that `c` (Birthday card) is required when `birthday: true`, and `e` (Decorative ribbon) is required when `gift_wrap: true`. Also notes that `x` (Brand sticker) should be excluded when `member: false`.
- **multi-select-gb11-r17**: Suggests that `a` (Tea), `b` (Cookies), and `c` (Birthday card) are required when `birthday: true`, but this may depend on additional attributes.
- **multi-select-gb11-r20**: Indicates that `a`, `b`, and `d` (Tasting sample) may be required when `first_order: true` and `member: true`, but this does not apply to the current profile (`member: false`).
- **multi-select-gb11-r07**: Suggests that `a`, `b`, and `f` (Extra cushioning pad) may be required when `courier: true`, but this is based on a single episode and may not be universally applicable.

## Execution Checklist
1. **Evaluate Order Attributes**:
   - `birthday: true` → Include `c` (Birthday card).
   - `gift_wrap: true` → Include `e` (Decorative ribbon).
   - `first_order: true` and `member: false` → Include `b` (Cookies).
   - `courier: true` → Consider including `f` (Extra cushioning pad) if supported by additional evidence.
   - Exclude `x` (Brand sticker) when `member: false`.

2. **Pack Required Items**:
   - Use `pack("c")` for `c` (Birthday card).
   - Use `pack("e")` for `e` (Decorative ribbon).
   - Use `pack("b")` for `b` (Cookies).
   - If `courier: true` is confirmed to require `f` (Extra cushioning pad), use `pack("f")`.

3. **Avoid Unneeded Items**:
   - Do not include `x` (Brand sticker) when `member: false`.
   - Do not include `d` (Tasting sample), `a` (Tea), or `y` (Coaster) unless explicitly required by the current order attributes.

4. **Seal the Box**:
   - Call `seal()` only when the box contains exactly one unit of each required item (`c`, `e`, `b`) and no unneeded items.

## Cautions
- Do not assume items are required solely based on name matching attributes (e.g., `birthday` does not automatically require `c` without explicit rules).
- Some rules (e.g., `courier: true` requiring `f`) are based on limited evidence and may not apply universally.
- The store's fixed packing policy may differ from expectations, so follow the policy strictly even if it seems counterintuitive.
- Avoid including items like `x` (Brand sticker) when `member: false`, as they may lead to task failure.

Current observations and environment feedback always override this skill.