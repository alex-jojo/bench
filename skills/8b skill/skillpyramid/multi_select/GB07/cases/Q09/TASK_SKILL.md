# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes and applying conditional rules to include/exclude items.

## Possible Strategies
1. **Evaluate Attributes**: Check the values of `birthday`, `member`, `gift_wrap`, `courier`, and `first_order`.
2. **Apply Conditional Rules**:
   - Include `a` (Tea) if `member` or `first_order` is true.
   - Include `b` (Cookies) if `member` or `first_order` is true.
   - Include `c` (Birthday card) if `birthday` is true.
   - Include `d` (Tasting sample) if `courier` is true.
   - Always include `f` (Extra cushioning pad).
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Exclude `y` (Coaster) unless explicitly required.
3. **Pack Items**: Use `pack(item)` for each required item based on the above rules.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items and no extras.

## Retrieved Lessons
- **Conditional Inclusion**: Items are required based on attribute combinations, not individual attributes.
- **Mandatory Items**: `f` (Extra cushioning pad) is always included.
- **Attribute Dependencies**: `a` and `b` depend on `member` or `first_order`; `c` on `birthday`; `d` on `courier`; `e` on `gift_wrap`.
- **Exclusions**: `y` (Coaster) is excluded unless a specific rule mandates it.

## Execution Checklist
- **Check Attributes**: Confirm `birthday`, `member`, `gift_wrap`, `courier`, and `first_order` values.
- **Pack Required Items**:
  - `a` (Tea) ✅ (member/first_order true)
  - `b` (Cookies) ✅ (member/first_order true)
  - `c` (Birthday card) ✅ (birthday true)
  - `d` (Tasting sample) ✅ (courier true)
  - `e` (Decorative ribbon) ✅ (gift_wrap true)
  - `f` (Extra cushioning pad) ✅ (always required)
- **Seal Box**: Ensure no unneeded items (e.g., `y`) are included. Call `seal()` after confirming exact item counts.

## Cautions
- **Avoid Assumptions**: Do not include items without explicit attribute-based rules.
- **Mandatory Inclusion**: Always include `f` (Extra cushioning pad) regardless of attributes.
- **Exclude Uncertain Items**: `y` (Coaster) is excluded unless a specific rule mandates it.
- **Validate Counts**: Ensure exactly one unit of each required item before sealing.

Current observations and environment feedback always override this skill.