# Room Setup for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes, ensuring proper states for presentations while adhering to the fixed setup policy.

## Possible Strategies
1. **Analyze Booking Attributes**: Confirm `presentation: true`, `remote_attendees: false`, `training: false`, `large_meeting: false`, `breakout_groups: false`.
2. **Identify Required Devices**: 
   - **Required On**: `a`, `b`, `c`, `e` (from `presentation: true` and `training: false` rules).
   - **Required Off**: `f`, `y` (default policy for non-critical devices).
3. **Adjust Devices**: 
   - Turn `c` on if it is not already on.
   - Ensure `d` remains on (per `breakout_groups: false` rule).
4. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr06-r12**: For `presentation: true`, devices `a`, `b`, `c`, `e` must be on. `f` and `y` must be off.
- **multi-select-mr06-r03**: `breakout_groups: false` requires `d` to be on. `training: false` requires `e` to be off (but `e` is already on in the initial state).
- **device-setup-for-training-and-breakout-groups**: `presentation: true` mandates `a` and `c` to be on. `remote_attendees: false` allows `d` to stay on.

## Execution Checklist
- **Check `c` State**: If `c` is off, call `set_device("c", true)`.
- **Verify `d` State**: Ensure `d` remains on (no action needed if already on).
- **Confirm `f` and `y`**: Ensure they are off (no action needed if already off).
- **Call `ready()`**: Only after all required devices are on and others are off.

## Cautions
- **Ambiguity in `d`**: `d` is required by `breakout_groups: false`, but its necessity for `presentation` is untested. Leave it on as per policy.
- **Unresolved `e` State**: `e` is on initially but `training: false` suggests it should be off. However, `presentation` may override this. No action needed if `e` is already on.
- **Action Space Limitations**: Cannot execute commands not in the provided `action_space`. Proceed with `set_device` and `ready` only.
Current observations and environment feedback always override this skill.