# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Item Selection based on order attributes (birthday, member, courier, first_order, gift_wrap)

## Possible Strategies
Determine required items by evaluating shelf candidates against order attributes using the fixed packing policy. Pack exactly one unit of each required item before sealing.

## Retrieved Lessons
- **multi-select-gb09-r09**: Confirmed that when courier is true, items a (Tea), b (Cookies), and f (Extra cushioning pad) are required. However, this was under conditions where birthday, member, and first_order were false.
- **multi-select-gb09-r18**: Indicates that when courier is true, item f is required. Also shows that when first_order is true, items a and b are required, but this doesn't apply here as first_order is false.
- **multi-select-gb09-r20**: Suggests that when gift_wrap is true, item y (Coaster) is not required, but this doesn't apply here as gift_wrap is false.

## Execution Checklist
1. **Evaluate courier status**: If true, include item f (Extra cushioning pad).
2. **Evaluate birthday status**: If true, include item c (Birthday card) as it was included in R04 when birthday was true.
3. **Avoid overpacking**: Do not include items not explicitly required by the current attributes (e.g., a, b, e, d, x, y).
4. **Seal the box**: Confirm the box contains exactly one unit of each required item (c and f) and no extras.

## Cautions
- Must strictly adhere to "exactly one unit" rule for required items.
- Cannot assume item requirements not explicitly defined by the packing policy.
- Courier delivery may require specific protective items (like f) not present in all profiles.
- The inclusion of item c (Birthday card) when birthday is true is inferred from R04 but needs confirmation with additional data.

Current observations and environment feedback always override this skill.