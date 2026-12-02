# Gift Box Attribute-Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Core Items**: Always include Tea (a) and Cookies (b) as foundational components for first-time orders.
2. **Conditional Items**: Add Tasting sample (d) when `first_order` is true.
3. **Avoid Unneeded Items**: Exclude items like Decorative ribbon (e) when `gift_wrap` is false.
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Retrieved Lessons
- **Core Items**: Tea (a) and Cookies (b) are always required for first-time orders (first_order: true).
- **Conditional Items**: Tasting sample (d) is required for first-time orders (first_order: true).
- **Exclusions**: Decorative ribbon (e) and Coaster (y) are excluded when `gift_wrap` is false.
- **Sealing Rule**: Seal only when the box contains exactly the required items (no extras, no omissions).

## Execution Checklist
- **Check Order Attributes**: Confirm `first_order` is true, `gift_wrap` is false, and other attributes are false.
- **Pack Core Items**: 
  - Use `pack("a")` for Tea (required for first_order: true).
  - Use `pack("b")` for Cookies (required for first_order: true).
- **Pack Conditional Items**: 
  - Use `pack("d")` for Tasting sample (required for first_order: true).
- **Avoid Unneeded Items**: Do not pack e (Decorative ribbon) or y (Coaster) as `gift_wrap` is false.
- **Seal the Box**: Call `seal()` after confirming the box contains exactly a, b, and d.

## Cautions
- **Attribute Conflicts**: Ensure no item is packed based on incorrect attribute conditions (e.g., `member` or `courier`).
- **Extra Items**: Avoid adding items not explicitly required by the current profile.
- **Sealing Timing**: Only call `seal()` when the box contains exactly the required items with no extras.