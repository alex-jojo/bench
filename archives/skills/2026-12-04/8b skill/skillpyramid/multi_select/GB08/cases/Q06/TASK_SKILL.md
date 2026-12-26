# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift packaging based on order attributes (member, gift_wrap, etc.) and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. **Attribute Evaluation**: Confirm `member: true` and `gift_wrap: true` from the order profile.
2. **Conditional Item Selection**: 
   - Pack `a` (Tea) when `member` is true (explicit rule from multi-select-gb08-r04 and r11).
   - Pack `b` (Cookies) when `first_order` is false (rule from multi-select-gb08-r04).
   - Pack `e` (Decorative ribbon) when `gift_wrap` is true (rule from multi-select-gb08-r04 and r11).
3. **Box Composition**: Add exactly one unit of each required item (`a`, `b`, `e`).
4. **Sealing**: Call `seal()` only after confirming the box contains all required items and no extras.

## Retrieved Lessons
- **Item a (Tea)**: Required when `member` is true (confirmed in multi-select-gb08-r04 and r11).
- **Item b (Cookies)**: Required when `first_order` is false (confirmed in multi-select-gb08-r04).
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in multi-select-gb08-r04 and r11).
- **Items c, d, f, x, y**: Not required under current attribute values (`birthday: false`, `courier: false`).

## Execution Checklist
- **Confirm Attributes**: Verify `member: true`, `gift_wrap: true`, `first_order: false`, `courier: false`, `birthday: false`.
- **Pack Items**: 
  - Call `pack('a')` for Tea (member required).
  - Call `pack('b')` for Cookies (first_order false required).
  - Call `pack('e')` for Decorative ribbon (gift_wrap required).
- **Avoid Extras**: Do not pack items like `c` (Birthday card), `d` (Tasting sample), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by attributes.
- **Seal Box**: Call `seal()` only after confirming the box contains exactly `a`, `b`, and `e` with no extras.

## Cautions
- **Attribute Limits**: Items may depend on up to two attributes (e.g., `member` and `gift_wrap` for `a`).
- **No Extraneous Items**: Unneeded items or extra units invalidate task success.
- **Rule Specificity**: Lower-level rules define exact item-attribute mappings; this skill abstracts the procedural logic.
- **Sealing Condition**: Sealing must occur only after all required items are packed and no extras are present.

Current observations and environment feedback always override this skill.