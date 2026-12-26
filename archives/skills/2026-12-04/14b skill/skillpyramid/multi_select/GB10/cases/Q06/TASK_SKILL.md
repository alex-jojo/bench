# Gift Box Packing Policy for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for store members requesting gift wrap, following the store's fixed policy that evaluates items against member and gift_wrap attributes.

## Possible Strategies
Determine required items by evaluating member and gift_wrap attributes against the store's packing policy, then pack and seal the box.

## Retrieved Lessons
- multi-select-gb10-r18: When gift_wrap is true, pack item e (Decorative ribbon). When gift_wrap or first_order is true, pack item b (Cookies).
- multi-select-gb10-r13: When gift_wrap is true, pack item e (Decorative ribbon). Standard items a, b, and d are included but only when explicitly required by attributes.

## Execution Checklist
1. Confirm current order attributes: member is true, gift_wrap is true, birthday is false, first_order is false, courier is false.
2. Evaluate item requirements:
   - Item e (Decorative ribbon): Required when gift_wrap is true.
   - Item b (Cookies): Required when gift_wrap or first_order is true.
   - Other items: No rules apply for current attributes.
3. Pack items:
   - Call pack("e") for Decorative ribbon.
   - Call pack("b") for Cookies.
4. Seal the box when all required items are present and no extras are added.

## Cautions
- Must strictly follow the store's policy of evaluating items against at most two attributes (member and gift_wrap in this case).
- Cannot assume item requirements beyond the given attributes (birthday=false, first_order=false, courier=false).
- Must avoid adding items not required by the current order profile (e.g., Tea, Tasting sample, Brand sticker, Coaster).

Current observations and environment feedback always override this skill.