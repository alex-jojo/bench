# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, courier, first_order, gift_wrap) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. **Attribute Evaluation**: Check the values of `birthday`, `courier`, `first_order`, and `gift_wrap`.
2. **Item Inclusion Rules**:
   - Include `a` (Tea) and `b` (Cookies) if `first_order` is true.
   - Include `c` (Birthday card) if `birthday` is true.
   - Include `f` (Extra cushioning pad) if `courier` is true.
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Exclude `d`, `x`, and `y` unless explicitly required by other rules.
3. **Packing**: Use `pack(item)` for each required item based on the above rules.
4. **Sealing**: Call `seal()` only when the box contains exactly the required items and no extras.

## Retrieved Lessons
- **Conditional Inclusion**: Items are required based on attribute combinations, not individual attributes (e.g., `first_order` triggers `a` and `b`).
- **Mandatory Items**: `f` (Extra cushioning pad) is always required for courier deliveries.
- **Gift Wrap Dependency**: `e` (Decorative ribbon) is required when `gift_wrap` is true.
- **Birthday Card**: `c` is required only when `birthday` is true.
- **Exclusions**: `d`, `x`, and `y` are not required under the current profile.

## Execution Checklist
- **Verify Attributes**: Confirm `birthday: true`, `courier: true`, `first_order: true`, `gift_wrap: true`.
- **Pack Items**:
  - Call `pack(a)`, `pack(b)`, `pack(c)`, `pack(e)`, `pack(f)` in any order.
- **Avoid Extras**: Do not pack `d`, `x`, or `y` as they are not required.
- **Seal Box**: Call `seal()` only after confirming the box contains exactly `[a, b, c, e, f]` with one unit each.

## Cautions
- **No Assumptions**: Do not include items without explicit attribute-based rules (e.g., `x` and `y` are excluded).
- **Seal Only Once**: Call `seal()` only when the box contains exactly the required items and no extras.
- **Attribute Dependencies**: `first_order` and `courier` jointly determine required items (e.g., `a`, `b`, and `f`).

Current observations and environment feedback always override this skill.