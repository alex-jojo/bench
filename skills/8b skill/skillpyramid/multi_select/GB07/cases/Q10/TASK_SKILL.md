# Conditional Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes (birthday, member, courier) and applying conditional rules to include/exclude items.

## Possible Strategies
1. **Evaluate Attributes**: Check `birthday`, `member`, `courier`, and other attributes.
2. **Apply Conditional Rules**:
   - Include **a (Tea)** and **b (Cookies)** if `member` or `first_order` is true.
   - Include **c (Birthday card)** if `birthday` is true.
   - Include **d (Tasting sample)** if `courier` is true.
   - Always include **f (Extra cushioning pad)**.
   - Include **e (Decorative ribbon)** if `gift_wrap` is true.
   - Exclude **y (Coaster)** unless explicitly required.
3. **Pack Items**: Use `pack(item)` for each required item.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items.

## Retrieved Lessons
- **Conditional Inclusion**: Items like `a`, `b`, and `c` depend on specific attributes (e.g., `member`, `birthday`).
- **Fixed Requirements**: `f` (Extra cushioning pad) is always required.
- **Exclusion Rules**: `y` (Coaster) is excluded unless a rule mandates it.

## Execution Checklist
- **Check Attributes**: Confirm `birthday: true`, `member: true`, `courier: true`.
- **Pack Required Items**:
  - `a` (Tea) - `member` is true.
  - `b` (Cookies) - `member` is true.
  - `c` (Birthday card) - `birthday` is true.
  - `d` (Tasting sample) - `courier` is true.
  - `f` (Extra cushioning pad) - Always required.
- **Avoid Extras**: Ensure no unneeded items (e.g., `e`, `y`).
- **Seal Box**: Call `seal()` after confirming exactly one unit of each required item.

## Cautions
- **Do Not Assume**: Rules may vary; verify against explicit policy.
- **Birthday Card**: Required only if `birthday` is true.
- **Courier Cushioning**: Always include `f` for courier deliveries.
- **Gift Wrap**: `e` (Decorative ribbon) is only required if `gift_wrap` is true.
- **Member Benefits**: `a` and `b` are included due to `member` being true, not `first_order`.

Current observations and environment feedback always override this skill.