# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box, adhering to the store's fixed packing policy.

## Possible Strategies
1. **Identify Required Items**: Check each shelf item against the order attributes (birthday, member, first_order, gift_wrap, courier) to determine if it is required.
2. **Apply Policy Rules**: Use the store's fixed packing policy to decide which items are always required, never required, or required based on up to two attributes.
3. **Pack and Seal**: Pack exactly one unit of each required item and seal the box when it contains exactly one unit of every required item.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Determines packing requirements based on order attributes.
- **multi-select-gb04-r18**: Gift Box Packing for Birthday, Gift Wrap, and First Order.
- **multi-select-gb04-r20**: Gift Box Packing for Order Attributes.
- **multi-select-gb04-r15**: First Order and Gift Wrap Conditions.

## Execution Checklist
- **Check Order Attributes**: Confirm the current order attributes (birthday: false, member: false, first_order: true, gift_wrap: false, courier: false).
- **Determine Required Items**: 
  - **First Order (true)**: Requires "Tea" (a), "Cookies" (b), and "Tasting sample" (d).
  - **Birthday (false)**: No "Birthday card" (c) required.
  - **Gift Wrap (false)**: No "Decorative ribbon" (e) required.
  - **Other Items**: Not required based on current attributes.
- **Pack Items**: Call `pack(a)`, `pack(b)`, and `pack(d)`.
- **Seal Box**: Call `seal()` once the box contains exactly one unit of each required item.

## Cautions
- **Attribute Matching**: Ensure items are only packed if they match the required attributes (e.g., first_order, birthday).
- **Avoid Extra Items**: Do not pack items not required by the policy to avoid penalties.
- **Sealing Conditions**: Seal only when the box contains exactly one unit of each required item and no others.
- **Current Attributes**: The current order has first_order: true, so focus on items required for first_order.