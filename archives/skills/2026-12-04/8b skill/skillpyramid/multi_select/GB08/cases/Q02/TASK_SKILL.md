# Conditional Gift Box Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item for a birthday order that is also a first purchase, following conditional rules based on order attributes.

## Possible Strategies
1. **Attribute Evaluation**: Confirm `birthday: true` and `first_order: true` as the active attributes.
2. **Conditional Item Selection**: 
   - Include **item c (Birthday card)** because `birthday` is true (per multi-select-gb08-r04).
   - Include **item b (Cookies)** because `first_order` is true (per multi-select-gb08-r11).
   - Exclude other items like `a`, `d`, `e`, `f`, `x`, `y` as they depend on unmet attributes (e.g., `member`, `courier`, `gift_wrap`).
3. **Box Composition**: Add exactly one unit of `b` and `c`.
4. **Sealing**: Call `seal()` only after confirming the box contains only `b` and `c`.

## Retrieved Lessons
- **multi-select-gb08-r04**: Birthday cards are required when `birthday: true`.
- **multi-select-gb08-r11**: Cookies are required when `first_order: true`.
- **gift-box-packing-policy-based-on-order-attributes**: Items must depend on up to two attributes; avoid unneeded items.
- **conditional-gift-box-packing-framework**: Validate final box contains exactly required items and no extras.

## Execution Checklist
- **Attribute Check**: Confirm `birthday: true` and `first_order: true`.
- **Item Selection**: 
  - Pack `b` (Cookies) if `first_order: true`.
  - Pack `c` (Birthday card) if `birthday: true`.
- **Exclusion Check**: Ensure no other items (e.g., `a`, `d`, `e`, `f`, `x`, `y`) are added.
- **Sealing**: Call `seal()` only after confirming the box contains exactly `b` and `c`.

## Cautions
- **Rule Conflicts**: If multiple rules apply, prioritize `birthday` and `first_order` conditions.
- **Untested Items**: Avoid adding items like `a`, `d`, `e`, `f`, `x`, `y` unless explicitly required by attributes.
- **Attribute Overlaps**: Verify no item depends on more than two attributes (e.g., `birthday` and `gift_wrap`).
- **Sealing Timing**: Do not seal until the box contains exactly the required items and no extras.

Current observations and environment feedback always override this skill.