# Gift Box Packing for First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a first-order gift box when birthday, member, and gift_wrap attributes are false, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. Identify required items based on `first_order=true` and other attributes being false.
2. Pack exactly one unit of each required item.
3. Seal the box with no extra items.

## Retrieved Lessons
- **Item a (Tea)**: Required when `member` is false or `first_order` is true (confirmed in R02 and R05).
- **Item b (Cookies)**: Required when `first_order` is true (confirmed in R05 and R02).
- **Item d (Tasting sample)**: Required when `first_order` is true (confirmed in R05).
- **Items c, e, f, x, y**: Not required under this profile (no evidence of inclusion in successful attempts).

## Execution Checklist
1. **Check Attributes**: Confirm `first_order=true`, `birthday=false`, `member=false`, `gift_wrap=false`, `courier=false`.
2. **Pack Items**:
   - Call `pack("a")` (Tea) first (required for first_order).
   - Call `pack("b")` (Cookies) next (required for first_order).
   - Call `pack("d")` (Tasting sample) third (required for first_order).
3. **Verify Box**:
   - Ensure box contains exactly `["a", "b", "d"]` with no extras.
4. **Seal Box**:
   - Call `seal()` only after confirming all required items are present and no others are included.

## Cautions
- **Avoid Extra Items**: Do not include `c`, `e`, `f`, `x`, or `y` unless explicitly required by other attributes (not applicable here).
- **Profile Specificity**: This strategy assumes `first_order=true` and other attributes are false. Adjust if attributes change.
- **No Reward for Unneeded Items**: Packing unneeded items (e.g., `x`) results in 0 reward and may lead to task failure.

Current observations and environment feedback always override this skill.