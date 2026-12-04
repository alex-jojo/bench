# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required based on the order's attributes (member, gift_wrap, courier) and pack exactly one unit of each required item before sealing the box.

## Possible Strategies
1. Evaluate each shelf item against the packing policy using the current order attributes.
2. Pack one unit of each required item identified by the policy.
3. Seal the box only when all required items are packed and no extras are present.

## Retrieved Lessons
- **multi-select-gb09-r09**: When courier is true, items a (Tea), b (Cookies), and f (Extra cushioning pad) are required. However, this was under different attribute conditions (other attributes false).
- **multi-select-gb09-r18**: When courier is true, f (Extra cushioning pad) is required. Items a and b are required when first_order is true, which is not the case here.
- **multi-select-gb09-r20**: When courier is true, f is required. When gift_wrap is true, y (Coaster) is not required (evidence from failed task).

## Execution Checklist
1. **Check order attributes**: Current attributes are member: true, gift_wrap: true, courier: true, birthday: false, first_order: false.
2. **Evaluate item requirements**:
   - **a (Tea)**: Not required (first_order is false).
   - **b (Cookies)**: Not required (first_order is false).
   - **c (Birthday card)**: Not required (birthday is false).
   - **d (Tasting sample)**: No evidence of requirement.
   - **e (Decorative ribbon)**: Not required (observed as unneeded in r09).
   - **f (Extra cushioning pad)**: Required (courier is true).
   - **x (Brand sticker)**: No evidence of requirement.
   - **y (Coaster)**: Not required (gift_wrap is true, and inclusion caused failure in r20).
3. **Pack required items**: Use `pack("f")` to add one unit of Extra cushioning pad.
4. **Seal the box**: Confirm the box contains exactly one unit of f and no other items. Use `seal()`.

## Cautions
- Do not assume items are required without explicit policy justification.
- Avoid adding extra copies of any item.
- Ensure all required items are included before sealing.
- If uncertain about item requirements, refer to historical records and avoid overgeneralizing from single examples.

Current observations and environment feedback always override this skill.