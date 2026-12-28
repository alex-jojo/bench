# Gift Box Packing Policy for Profile-30

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack in a gift box based on order attributes (birthday, first_order, member) and seal the box when all required items are packed exactly once.

## Possible Strategies
1. Evaluate order attributes to identify required items.
2. Pack each required item exactly once using `pack(item)`.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy**: Items are required based on specific order attributes (e.g., birthday, first_order, member).
- **multi-select-gb09-r11**: Items like `d` (Tasting sample) are required if `gift_wrap` is false.
- **multi-select-gb09-r16**: Items like `a` (Tea) and `b` (Cookies) are required for `first_order`.

## Execution Checklist
1. **Check order attributes**: 
   - `birthday` is true → require `a` (Tea) and `b` (Cookies).
   - `first_order` is true → require `a` (Tea) and `b` (Cookies).
   - `gift_wrap` is false → require `d` (Tasting sample).
   - `member` is true → do not require `x` (Brand sticker).
   - `courier` is false → do not require `f` (Extra cushioning pad).
2. **Pack required items**:
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
   - Call `pack("d")` to add Tasting sample.
3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (`a`, `b`, `d`) and no other items.

## Cautions
- **Do not add extra items**: Only pack items explicitly required by the policy.
- **Verify exact quantities**: Ensure each required item is packed exactly once.
- **Sealing restrictions**: Seal only when the box contains exactly the required items and no extras.
- **Profile-specific rules**: Adjust based on current attributes (e.g., `gift_wrap` false requires `d`).
- **Environment feedback**: Always override the skill with current observations if they conflict.