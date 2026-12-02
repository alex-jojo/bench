# Room Setup for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session by turning on required devices and turning off non-required devices based on booking attributes.

## Possible Strategies
1. Turn on devices required by the `training` attribute.
2. Turn off devices not required by any attribute.
3. Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **device-configuration-policy**: Training requires devices `a`, `b`, and `c` to be on. Devices `e` is on by default for training.
- **multi-select-mr02-r11**: Training mandates device `e` to be on (already satisfied). Breakout groups (false) do not affect `f` and `y`.
- **multi-select-mr02-r06**: Training requires `c` to be on (already satisfied). `f` and `y` should be off if not required by other attributes.

## Execution Checklist
1. **Check Initial State**: Devices `c`, `e`, `f`, `y` are on. Devices `a` and `b` are off.
2. **Activate Required Devices**:
   - Turn on `a` (training requires it).
   - Turn on `b` (training requires it).
3. **Deactivate Non-Required Devices**:
   - Turn off `f` (not required for training).
   - Turn off `y` (not required for training).
4. **Final Verification**:
   - Confirm devices `a`, `b`, `c`, and `e` are on.
   - Confirm devices `f` and `y` are off.
   - Call `ready()` to complete setup.

## Cautions
- Ensure no other attributes (e.g., `breakout_groups`, `remote_attendees`) inadvertently affect device states.
- Verify device catalog IDs match the system's definitions to avoid errors.
- If `calls_left` is exhausted before completion, the task will fail.

Current observations and environment feedback always override this skill.