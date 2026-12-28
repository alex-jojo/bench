# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, gift_wrap, member) and seal the box.

## Possible Strategies
Evaluate each shelf item against the order's attributes to determine required items. Pack items based on the following rules:
- **Birthday**: Include "c (Birthday card)" if `birthday` is true.
- **Gift Wrap**: Include "a (Tea)", "b (Cookies)", "d (Tasting sample)", and "e (Decorative ribbon)" if `gift_wrap` is true.
- **Member**: Include "x (Brand sticker)" if `member` is true.
- **Courier**: Exclude "f (Extra cushioning pad)" if `courier` is false.
- **First Order**: Not applicable in this profile (first_order is false).
- **Coaster**: Never required.

## Retrieved Lessons
- "gift-packing-based-on-order-attributes": Use attribute-driven logic for item inclusion.
- "multi-select-gb05-r05": Pack "x (Brand sticker)" when `member` is true, even if unconfirmed.

## Execution Checklist
1. **Check Attributes**: Confirm `birthday: true`, `gift_wrap: true`, `member: true`, `courier: false`.
2. **Pack Required Items**:
   - Call `pack("a")` (Tea)
   - Call `pack("b")` (Cookies)
   - Call `pack("c")` (Birthday card)
   - Call `pack("d")` (Tasting sample)
   - Call `pack("e")` (Decorative ribbon)
   - Call `pack("x")` (Brand sticker)
3. **Seal Box**: Call `seal()` after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Only include items explicitly required by attributes (e.g., "x" when `member` is true).
- Do not add unconfirmed items (e.g., "f" when `courier` is false).
- Ensure the sealed box matches the required items derived from attributes.
- Current observations and environment feedback always override this skill.