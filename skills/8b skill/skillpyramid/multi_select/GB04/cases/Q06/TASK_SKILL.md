# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required items for a gift box based on the `gift_wrap` and `member` attributes, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. **Base Requirement (gift_wrap = true)**: Pack `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon) as core gift wrapping items.
2. **Member-Specific Items**: No additional items required for `member = true` when `gift_wrap` is true.
3. **Conditional Additions**: 
   - `c` (Birthday card) is required only if `birthday = true` (not applicable here).
   - `a` and `b` are added for `first_order = true` (not applicable here).
4. **Sealing**: Confirm no extras or omissions before sealing.

## Retrieved Lessons
- **gift-wrap-base-items**: Always include `a`, `b`, and `e` when `gift_wrap` is true.
- **gift-wrap-required-items**: Avoid adding `c` when `birthday = false`.
- **multi-select-gb04-r15**: Member status does not trigger additional items when `gift_wrap` is true.

## Execution Checklist
- **State Check 1**: Confirm `gift_wrap = true` and `member = true` in the order profile.
- **Action 1**: Call `pack("a")` to add Tea (required for gift wrapping).
- **Action 2**: Call `pack("b")` to add Cookies (required for gift wrapping).
- **Action 3**: Call `pack("e")` to add Decorative ribbon (required for gift wrapping).
- **Final Action**: Call `seal()` only after confirming the box contains exactly `a`, `b`, and `e` with no extras.

## Cautions
- **Avoid Unneeded Items**: Do not include `c`, `d`, `f`, `x`, or `y` as they are not required under these conditions.
- **No Duplicates**: Each item is packed exactly once; no additional units are needed.
- **Sealing Condition**: Only seal when the box contains precisely the required items (`a`, `b`, `e`) and no others.

Current observations and environment feedback always override this skill.