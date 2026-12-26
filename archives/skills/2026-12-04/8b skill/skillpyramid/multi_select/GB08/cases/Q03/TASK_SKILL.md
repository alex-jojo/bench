# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box according to store policy.

## Possible Strategies
1. **Attribute Evaluation**: Check `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` to determine applicable rules.
2. **Conditional Item Selection**: 
   - Pack `a` (Tea) if `member` is true.
   - Pack `b` (Cookies) if `first_order` is true.
   - Pack `c` (Birthday card) if `birthday` is true.
   - Avoid packing `d`, `e`, `f`, `x`, or `y` unless explicitly required by other attributes.
3. **Box Composition**: Add exactly one unit of each required item.
4. **Sealing**: Call `seal()` only after confirming the box contains all required items and no extras.

## Retrieved Lessons
- **Item a (Tea)**: Required when `member` is true (from `multi-select-gb08-r04` and `multi-select-gb08-r20`).
- **Item b (Cookies)**: Required when `first_order` is true (from `multi-select-gb08-r20`).
- **Item c (Birthday card)**: Required only if `birthday` is true (from `multi-select-gb08-r04`).
- **Items d, e, f, x, y**: Not required under current attribute values (`courier: false`, `gift_wrap: false`).

## Execution Checklist
- **Attribute Check**: Confirm `birthday: true`, `member: true`, `first_order: true`, `gift_wrap: false`, `courier: false`.
- **Item Selection**: 
  - Pack `a` (Tea) for `member: true`.
  - Pack `b` (Cookies) for `first_order: true`.
  - Pack `c` (Birthday card) for `birthday: true`.
- **Packing**: Use `pack("a")`, `pack("b")`, `pack("c")` in any order.
- **Sealing**: Call `seal()` after confirming the box contains exactly `a`, `b`, and `c`.

## Cautions
- **Attribute Limits**: Items may depend on up to two attributes (e.g., `member` and `first_order` for `a` and `b`).
- **No Extraneous Items**: Avoid packing `d`, `e`, `f`, `x`, or `y` unless explicitly required.
- **Rule Specificity**: Lower-level rules define exact item-attribute mappings; this skill abstracts the procedural logic.
- **Sealing Timing**: Reserve `seal()` for the final step to ensure no extra items are included.

Current observations and environment feedback always override this skill.