# Configure Room for Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (e.g., `training`, `large_meeting`) and initial device states to ensure all required devices are on and others are off.

## Possible Strategies
1. **Analyze Booking Attributes**: Identify which attributes are true (e.g., `training: true`, `large_meeting: true`).
2. **Apply Rules**: 
   - **Training (true)**: Turn on `a`, `c`. Turn off `f`, `x`.
   - **Large Meeting (true)**: Turn on `a`, `b`, `f`. Turn off `d`, `y`.
3. **Adjust Devices**: Sequentially set switches using `set_device` while verifying the final state matches the policy.
4. **Confirm Setup**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Use attributes to determine device states. Prioritize rules for `large_meeting` over `training` when conflicts arise (e.g., `f` remains on due to `large_meeting` requirements).

## Execution Checklist
- **Check Attributes**: Confirm `training: true`, `large_meeting: true`.
- **Adjust Devices**:
  - Turn on `a` (required by both `training` and `large_meeting`).
  - Turn on `b` (required by `large_meeting`).
  - Turn off `y` (required by `large_meeting`).
  - Leave `f` on (priority given to `large_meeting` over `training`).
- **Verify Final State**: Ensure `a`, `b`, `c`, `e`, `f` are on; `d`, `x`, `y` are off.
- **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- **Conflict Resolution**: If `training` and `large_meeting` conflict (e.g., `f`), prioritize `large_meeting` rules.
- **Initial State**: Do not assume devices not in the initial on-list are off; verify explicitly.
- **Call Limit**: Reserve one call for `ready()` and ensure all adjustments fit within 12 calls.

Current observations and environment feedback always override this skill.