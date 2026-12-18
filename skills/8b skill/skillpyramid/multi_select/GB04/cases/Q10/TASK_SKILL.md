# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. **Identify Core Requirements**: 
   - When `gift_wrap` is true, pack base items `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon).
   - When `birthday` is true, pack `c` (Birthday card).
   - When `first_order` is true, pack `a` (Tea) and `b` (Cookies).
   - When `member` is true, pack `a` (Tea).
   - When `courier` is true, pack `f` (Extra cushioning pad).

2. **Verify Conditions**:
   - Check if `gift_wrap` is true to determine base items.
   - Confirm `birthday` status for `c` (Birthday card).
   - Check `first_order` for additional items.
   - Confirm `member` status for `a` (Tea).
   - Confirm `courier` status for `f` (Extra cushioning pad).

3. **Packing & Sealing**:
   - Pack exactly one unit of each required item.
   - Reserve one call to seal the box after confirming all required items are included.

## Retrieved Lessons
- **Core Gift Wrap Items**: Always required when `gift_wrap` is true (`a`, `b`, `e`).
- **Birthday Card**: Required when `birthday` is true (`c`).
- **Member Discount**: Adds `a` (Tea) when `member` is true.
- **Courier Delivery**: Adds `f` (Extra cushioning pad) when `courier` is true.
- **First Order**: Adds `a` and `b` when `first_order` is true.

## Execution Checklist
- **Check Order Attributes**: 
  - `birthday`: true → pack `c`.
  - `member`: true → pack `a`.
  - `courier`: true → pack `f`.
- **Pack Items**: 
  - `a` (Tea)
  - `c` (Birthday card)
  - `f` (Extra cushioning pad)
- **Seal Box**: Confirm no extra items and all required items are included.

## Cautions
- **Avoid Extra Items**: Do not pack items not explicitly required by the conditions.
- **Reserve Sealing Call**: Ensure one call is left to seal the box after packing.
- **Validate Conditions**: Double-check `gift_wrap`, `birthday`, `member`, and `courier` status to avoid missing required items.
- **No Item Removal**: Once packed, items cannot be removed.

Current observations and environment feedback always override this skill.