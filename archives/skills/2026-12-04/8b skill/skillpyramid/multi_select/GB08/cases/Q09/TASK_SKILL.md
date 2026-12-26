# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift packaging based on order attributes (birthday, courier, first_order, gift_wrap, member), pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. **Attribute Evaluation**: Check the values of `birthday`, `courier`, `first_order`, `gift_wrap`, and `member` to determine applicable rules.
2. **Conditional Item Selection**: 
   - Pack `a` (Tea) if `member` is true.
   - Pack `b` (Cookies) if `first_order` is true or `member` is true.
   - Pack `c` (Birthday card) if `birthday` is true.
   - Pack `d` (Tasting sample) if `courier` is true.
   - Pack `e` (Decorative ribbon) if `gift_wrap` is true.
   - Pack `f` (Extra cushioning pad) if `courier` is true.
   - Avoid packing `x` (Brand sticker) and `y` (Coaster) as their conditions are unresolved.
3. **Box Composition**: 
   - Add exactly one unit of each required item.
   - Avoid including unneeded items or extra units.
4. **Sealing**: 
   - Call `seal()` only after confirming the box contains all required items and no extras.

## Retrieved Lessons
- **Attribute-based Rules**: Items may depend on up to two attributes (e.g., `gift_wrap` and `birthday`).
- **Item-specific Conditions**: 
  - `a` (Tea): Required when `member` is true.
  - `b` (Cookies): Required when `first_order` or `member` is true.
  - `c` (Birthday card): Required only if `birthday` is true.
  - `d` (Tasting sample): Required when `courier` is true.
  - `e` (Decorative ribbon): Required when `gift_wrap` is true.
  - `f` (Extra cushioning pad): Required when `courier` is true.
- **Unresolved Items**: `x` (Brand sticker) and `y` (Coaster) have no confirmed rules and should be excluded unless explicitly required.

## Execution Checklist
- **Attribute Evaluation**: Confirm `birthday`, `courier`, `first_order`, `gift_wrap`, and `member` are all true.
- **Item Selection**: 
  - Pack `a`, `b`, `c`, `d`, `e`, and `f` based on attribute values.
  - Skip `x` and `y` due to unresolved conditions.
- **Packing**: Use `pack(item)` for each required item (a, b, c, d, e, f).
- **Sealing**: Call `seal()` after confirming the box contains exactly the required items.

## Cautions
- **Unresolved Items**: Avoid packing `x` and `y` unless additional rules are confirmed.
- **Attribute Conflicts**: Ensure no item is packed unless explicitly required by one or two attributes.
- **No Extraneous Items**: Unneeded items or extra units invalidate task success.
- **Rule Specificity**: Lower-level rules define exact item-attribute mappings; this skill abstracts the procedural logic.

Current observations and environment feedback always override this skill.