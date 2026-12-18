# Gift Box Conditional Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes and applying conditional rules to include/exclude items, then pack and seal the box.

## Possible Strategies
1. **Evaluate Order Attributes**: Check `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` values.
2. **Apply Conditional Rules**:
   - Include `a` (Tea) if `member` or `first_order` is true.
   - Include `b` (Cookies) if `member` or `first_order` is true.
   - Include `c` (Birthday card) if `birthday` is true.
   - Always include `f` (Extra cushioning pad).
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Exclude `y` (Coaster) unless explicitly required.
3. **Pack Items**: Use `pack(item)` for each required item.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items and no extras.

## Retrieved Lessons
- **Conditional Inclusion**: Items like `a`, `b`, and `c` depend on specific attributes (e.g., `first_order`, `birthday`). 
- **Always Required Items**: `f` (Extra cushioning pad) is always included, regardless of attributes.
- **Exclusion Rules**: Items like `y` (Coaster) are excluded unless explicitly required by attributes.

## Execution Checklist
- **Check Order Attributes**: Confirm `birthday: true`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: false`.
- **Include Required Items**:
  - Pack `a` (Tea) due to `first_order: true`.
  - Pack `b` (Cookies) due to `first_order: true`.
  - Pack `c` (Birthday card) due to `birthday: true`.
  - Pack `f` (Extra cushioning pad) always.
- **Exclude Unneeded Items**:
  - Skip `d` (Tasting sample) since `courier: false`.
  - Skip `e` (Decorative ribbon) since `gift_wrap: false`.
  - Skip `y` (Coaster) as no rule mandates it.
- **Seal the Box**: Call `seal()` after confirming exactly `a`, `b`, `c`, and `f` are included with no extras.

## Cautions
- **Avoid Assumptions**: Do not include items without explicit attribute-based rules.
- **Always Include `f`**: Extra cushioning pad is required regardless of attributes.
- **Exclude `y`**: Coaster is not required unless a specific rule mandates it.
- **Validate Final Box**: Ensure no extra items or omissions before sealing.

Current observations and environment feedback always override this skill.