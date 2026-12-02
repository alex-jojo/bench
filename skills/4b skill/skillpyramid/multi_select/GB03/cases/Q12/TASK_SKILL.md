# Gift Box Packing for First Order Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a first-order courier delivery, ensuring the box contains only the necessary items and is sealed correctly.

## Possible Strategies
1. **Attribute Analysis**: Evaluate the order profile (first_order: true, courier: true, member: false, birthday: false, gift_wrap: false) to determine required items.
2. **Fixed Policy Application**: Use the store's fixed packing policy to select items based on profile attributes.
3. **Item-Specific Rules**: 
   - **a (Tea)**: Required when `first_order` is true.
   - **d (Tasting sample)**: Required when `courier` is true.
   - **f (Extra cushioning pad)**: Required when `courier` is true.

## Retrieved Lessons
- **multi-select-gb03-r11**: Confirms `a` is required for `first_order`, `d` for `courier`, and `f` for `courier`.
- **multi-select-gb03-r16**: Validates `a`, `d`, and `f` as required items under courier delivery.
- **multi-select-gb03-r20**: Highlights that `member` status affects item inclusion, but since `member` is false here, it does not apply.

## Execution Checklist
1. **Pack** item `a` (Tea) if `first_order` is true.
2. **Pack** item `d` (Tasting sample) if `courier` is true.
3. **Pack** item `f` (Extra cushioning pad) if `courier` is true.
4. **Seal** the box only after confirming it contains exactly one unit of each required item (`a`, `d`, `f`) and no others.

## Cautions
- **Policy Compliance**: Ensure no extra items are packed. Items like `b`, `c`, `e`, `x`, or `y` are not required in this profile.
- **Courier-Specific Items**: `f` is required for courier delivery, but other items like `e` or `x` are not confirmed here.
- **Sealing Timing**: Reserve the final call for sealing only after all required items are packed once and no extras are added.
- **Attribute Dependencies**: Double-check that `first_order` and `courier` attributes are correctly applied to determine required items.