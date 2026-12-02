# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with `courier: true`, `gift_wrap: true`, and `member: true` attributes, then seal the box.

## Possible Strategies
1. **Attribute Evaluation**: Confirm `courier`, `gift_wrap`, `member`, `first_order`, and `birthday` values from the order profile.
2. **Item Selection**: 
   - Pack `a` (Tea) if `member` is true.
   - Pack `b` (Cookies) if `first_order` is false.
   - Pack `d` (Tasting sample) if `courier` is true.
   - Pack `e` (Decorative ribbon) if `gift_wrap` is true.
   - Pack `f` (Extra cushioning pad) if `courier` is true.
3. **Box Composition**: Add exactly one unit of each required item. Avoid unneeded items like `c` (Birthday card), `x` (Brand sticker), or `y` (Coaster).
4. **Sealing**: Call `seal()` only after confirming the box contains all required items and no extras.

## Retrieved Lessons
- **Item Dependencies**: 
  - `a` (Tea) is required for `member: true` (from multi-select-gb08-r04 and r20).
  - `b` (Cookies) is required for `first_order: false` (from multi-select-gb08-r04).
  - `d` (Tasting sample) and `f` (Extra cushioning pad) are required for `courier: true` (from multi-select-gb08-r04 and r20).
  - `e` (Decorative ribbon) is required for `gift_wrap: true` (from multi-select-gb08-r04 and r20).
- **Exclusion Rules**: 
  - `c` (Birthday card) is excluded when `birthday: false` (from multi-select-gb08-r04).
  - `x` (Brand sticker) and `y` (Coaster) have no confirmed rules in the provided data.

## Execution Checklist
- **Attribute Check**: Confirm `courier: true`, `gift_wrap: true`, `member: true`, `first_order: false`, `birthday: false` from the order profile.
- **Item Packing**: 
  - Call `pack(a)` for `member: true`.
  - Call `pack(b)` for `first_order: false`.
  - Call `pack(d)` for `courier: true`.
  - Call `pack(e)` for `gift_wrap: true`.
  - Call `pack(f)` for `courier: true`.
- **Sealing**: 
  - Call `seal()` only after confirming the box contains exactly `a`, `b`, `d`, `e`, `f` with no extras.
  - Ensure no additional calls are made (reserve one call for sealing).

## Cautions
- **Rule Specificity**: The packing rules are derived from observed patterns in historical data (e.g., multi-select-gb08-r04, r20). New attribute combinations may require adjustments.
- **No Extraneous Items**: Avoid adding `c`, `x`, or `y` unless explicitly required by untested rules.
- **Attribute Conflicts**: If multiple rules apply to the same item (e.g., `courier` triggering both `d` and `f`), prioritize the most specific condition.
- **Sealing Timing**: Do not call `seal()` until the box contains exactly the required items. Extra calls or incorrect items invalidate task success.