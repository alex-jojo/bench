# Gift Box Packing with Conditional Item Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift Box Packing with Conditional Item Selection based on order attributes (member, gift_wrap, etc.)

## Possible Strategies
1. Evaluate each shelf item against order attributes (member, gift_wrap, etc.) to determine inclusion.
2. Pack exactly one unit of each required item.
3. Seal the box when all requirements are met.

## Retrieved Lessons
- **multi-select-gb02-r10**: Emphasizes exact unit counts and attribute-based item selection. For example, `a` (Tea) and `b` (Cookies) are required when `first_order` is true, but this is not the case here.
- **multi-select-gb02-r06**: Highlights the importance of checking `member` and `gift_wrap` profile attributes. Items `a` (Tea) and `b` (Cookies) are always required, while `x` (Brand sticker) is never required.
- **multi-select-gb02-r15**: Confirms that `a` (Tea) and `b` (Cookies) are always required, and `c` (Birthday card) is not required when `birthday` is false. This aligns with the current order where `birthday` is false.

## Execution Checklist
1. **Check Order Attributes**: Confirm `member` is true and `gift_wrap` is true.
2. **Determine Required Items**:
   - **a (Tea)**: Always required based on consistent evidence across multiple retrieved skills.
   - **b (Cookies)**: Always required based on consistent evidence across multiple retrieved skills.
   - **f (Extra cushioning pad)**: Required when `courier` is true. Since `courier` is false in the current order, this item is not required.
   - **c (Birthday card)**: Not required when `birthday` is false, which is the case here.
   - **Other Items (d, e, x, y)**: No evidence of inclusion or exclusion based on current attributes. These items are not required.
3. **Pack Items**: Use the `pack(item)` command to add one unit of `a` (Tea) and `b` (Cookies) to the box.
4. **Seal the Box**: Use the `seal()` command only when the box contains exactly one unit of each required item (`a` and `b`) and no other items.

## Cautions
- Do not assume items are required based solely on name matching attributes (e.g., `gift_wrap` does not directly indicate the need for `e` (Decorative ribbon)).
- Verify item requirements against all applicable attributes (max 2 attributes per item).
- Ensure no duplicate items in the final box.
- If any item is packed that is not required, the task may fail despite correct inclusion of required items.

Current observations and environment feedback always override this skill.