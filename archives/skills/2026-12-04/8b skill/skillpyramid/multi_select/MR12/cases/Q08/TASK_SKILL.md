# Room Setup Policy Compliance

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (e.g., `large_meeting`) and ensure required devices are on while others are off.

## Possible Strategies
1. **Analyze Booking Attributes**: Confirm `large_meeting` is true.
2. **Apply Policy Rules**: 
   - Turn on `a`, `b`, `f` (required for large meetings).
   - Turn off `c`, `e`, `y` (non-required devices).
   - Ensure `d` remains off (already off in initial state).
3. **Final Verification**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **device-configuration-booking-attributes**:
  - Large meetings require `a`, `b`, `f` to be on.
  - Non-required devices like `c`, `e`, `y` must be off.
  - Conflicting rules (e.g., `breakout_groups`) are not applicable here.

## Execution Checklist
- **Check Initial State**: Devices on are `c`, `e`, `f`, `y`.
- **Set Device `a` to On**: Required for large meetings.
- **Set Device `b` to On**: Required for large meetings.
- **Set Device `c` to Off**: Not required for large meetings.
- **Set Device `e` to Off**: Not required for large meetings.
- **Set Device `y` to Off**: Required by large meeting policy.
- **Verify Final State**: Ensure `a`, `b`, `f` are on; `c`, `e`, `d`, `y` are off.
- **Call `ready()`**: When all device states match the policy.

## Cautions
- **Order Matters**: Adjust devices one at a time to avoid conflicts.
- **No Conflicts**: Assume policy rules are non-overlapping for this booking.
- **Final Check**: Always verify device states before calling `ready()`.

Current observations and environment feedback always override this skill.