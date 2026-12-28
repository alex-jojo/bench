# Gift Box Packing Policy Apply

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured approach to determine required items for a gift box based on order attributes and apply the fixed packing policy.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine if it is required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy**: Defines the fixed packing policy and sealing conditions.
- **multi-select-gb02-r07**: Indicates that `e` (Decorative ribbon) is required when `gift_wrap` is true.
- **multi-select-gb02-r09**: Specifies that `e` and `f` (Extra cushioning pad) are required when `gift_wrap` is true.

## Execution Checklist
- **Check order attributes**: `gift_wrap` is true, others are false.
- **Determine required items**:
  - `e` (Decorative ribbon): Required when `gift_wrap` is true.
  - `f` (Extra cushioning pad): Required when `gift_wrap` is true.
- **Pack items**: Call `pack('e')` and `pack('f')`.
- **Seal box**: Call `seal()` after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- Assumes the fixed packing policy applies.
- Does not account for environmental variations or edge cases not covered by retrieved skills.
- Ensure no extra items are packed beyond the required ones.
- Verify that the box is sealed only when all conditions are met.