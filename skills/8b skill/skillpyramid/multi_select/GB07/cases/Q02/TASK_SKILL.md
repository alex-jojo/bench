# Gift Box Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box by evaluating order attributes (birthday, first_order) and applying conditional rules to include/exclude items, then pack and seal the box.

## Possible Strategies
1. **Evaluate Attributes**: Check `birthday: true`, `first_order: true`, `gift_wrap: false`, `courier: false`, and `member: false`.
2. **Apply Conditional Rules**:
   - **Birthday Card (c)**: Required when `birthday` is true.
   - **Tea (a) and Cookies (b)**: Required for `first_order` true.
   - **Extra Cushioning Pad (f)**: Always required.
   - **Decorative Ribbon (e)**: Required only if `gift_wrap` is true (not needed here).
   - **Other Items (d, x, y)**: Not required under current attributes.
3. **Pack Items**: Use `pack(item)` for each required item.
4. **Seal Box**: Call `seal()` after confirming exactly the required items are included.

## Retrieved Lessons
- **Conditional Inclusion**: Items like `a`, `b`, and `c` are required based on `first_order` and `birthday` attributes.
- **Always Include**: `f` (Extra cushioning pad) is mandatory regardless of attributes.
- **Exclude Unneeded**: Items like `e`, `d`, `x`, and `y` are omitted unless specific conditions (e.g., `gift_wrap`) are met.

## Execution Checklist
- **Check Attributes**: Confirm `birthday` and `first_order` are true.
- **Pack Required Items**: 
  - `pack(a)` for Tea (first_order true)
  - `pack(b)` for Cookies (first_order true)
  - `pack(c)` for Birthday card (birthday true)
  - `pack(f)` for Extra cushioning pad (always required)
- **Verify Box Contents**: Ensure no extra items (e.g., `e`, `d`, `x`, `y`) are included.
- **Seal Box**: Call `seal()` only when the box contains exactly `a`, `b`, `c`, and `f`.

## Cautions
- **Fixed Policy**: The store uses a fixed policy; assume `f` is always required.
- **No Assumptions**: Do not include items without explicit attribute-based rules (e.g., `e` is excluded here).
- **Attribute Dependencies**: Some rules (e.g., `a` and `b` for `first_order`) are confirmed, but others (e.g., `d`) remain untested.
- **Seal Only When Ready**: Ensure the box contains exactly the required items before sealing.

Current observations and environment feedback always override this skill.