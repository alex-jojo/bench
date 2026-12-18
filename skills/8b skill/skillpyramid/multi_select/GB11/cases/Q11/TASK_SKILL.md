# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes for a gift box, ensuring exactly one unit of each required item is included and no extras.

## Possible Strategies
1. **Identify Required Items**: 
   - When `gift_wrap` is true, include `e` (Decorative ribbon) and `a`, `b`, `d` (Tea, Cookies, Tasting sample) as per conditional rules.
   - Exclude `c` (Birthday card) since `birthday` is false.
   - Avoid `f`, `x`, `y` (Extra cushioning pad, Brand sticker, Coaster) as they are not specified in applicable rules.
2. **Pack Items**: 
   - Use `pack(item)` for each required item exactly once.
3. **Seal the Box**: 
   - Call `seal()` only after confirming the box contains exactly the required items with no extras.

## Retrieved Lessons
- **Conditional Inclusion**: When `gift_wrap` is true, include `e`, `a`, `b`, and `d` as they are explicitly tied to this attribute in multiple skills.
- **Exclusion Rules**: Items like `c` (Birthday card) are excluded when `birthday` is false, and `f`, `x`, `y` are not mentioned in applicable rules.
- **Attribute Prioritization**: `gift_wrap` takes precedence over other attributes (e.g., `courier`, `first_order`) in determining item inclusion.

## Execution Checklist
- **Verify Order Attributes**: Confirm `gift_wrap` is true, `birthday` is false, and `first_order` is false.
- **Pack Required Items**: 
  - Call `pack("a")` for Tea.
  - Call `pack("b")` for Cookies.
  - Call `pack("d")` for Tasting sample.
  - Call `pack("e")` for Decorative ribbon.
- **Seal the Box**: After packing all required items, call `seal()` to finalize.

## Cautions
- **Avoid Overpacking**: Do not include items not explicitly tied to `gift_wrap` or other active attributes.
- **No Extra Units**: Ensure each required item is packed exactly once; avoid duplications.
- **Profile-Specific Rules**: The current profile (`gift_wrap`: true, `birthday`: false, `first_order`: false) dictates inclusion of `e`, `a`, `b`, `d` and exclusion of others.

Current observations and environment feedback always override this skill.