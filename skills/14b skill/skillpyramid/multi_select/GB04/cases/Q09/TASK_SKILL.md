# Gift Box Policy Implementation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on the customer's profile attributes (birthday, member, first_order, gift_wrap, courier) and seal the box.

## Possible Strategies
1. Evaluate each shelf item against the current order attributes to determine inclusion.
2. Pack each required item once, ensuring no extra copies or unneeded items.
3. Seal the box only when all required items are included and no others.

## Retrieved Lessons
- **multi-select-gb04-r10**: Confirmed that items a (Tea) and b (Cookies) are required when `first_order` is true. Item e (Decorative ribbon) is required when `gift_wrap` is true. Tasting sample (d) was excluded in this profile.
- **multi-select-gb04-r14**: Confirmed that item c (Birthday card) is required when `birthday` is true. Item e (Decorative ribbon) is required when `gift_wrap` is true.
- **multi-select-gb04-r04**: Confirmed that item f (Extra cushioning pad) is required when `courier` is true.

## Execution Checklist
1. **Check profile attributes**: Confirm `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` are all true.
2. **Determine required items**:
   - **a (Tea)**: Required due to `first_order` being true.
   - **b (Cookies)**: Required due to `first_order` being true.
   - **c (Birthday card)**: Required due to `birthday` being true.
   - **e (Decorative ribbon)**: Required due to `gift_wrap` being true.
   - **f (Extra cushioning pad)**: Required due to `courier` being true.
   - **d (Tasting sample)**: Not required (excluded in R10 despite `first_order` being true).
3. **Pack items**: Use `pack(item)` for each required item (a, b, c, e, f).
4. **Seal the box**: Use `seal()` when all required items are packed and no extras.

## Cautions
- Do not assume item requirements based on names (e.g., "Birthday card" does not automatically imply `birthday` is true).
- Avoid including unneeded items like d (Tasting sample) even if they seem conditionally relevant.
- Verify each item's inclusion criteria against the current order attributes explicitly.

Current observations and environment feedback always override this skill.