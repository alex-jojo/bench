# Setup Meeting Room for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a presentation by ensuring required devices are on and others are off based on the booking attributes.

## Possible Strategies
1. Identify required devices for presentation using policy and booking attributes.
2. Verify current device states against requirements.
3. Adjust devices as needed to match the target state.
4. Confirm room readiness by calling `ready()`.

## Retrieved Lessons
- **Device a and b**: Required for breakout groups (when `breakout_groups: true`), but not directly tied to presentation. However, they are already on in the initial state.
- **Device d**: Required for large meetings (`large_meeting: true`). Since `large_meeting: false`, it should be off.
- **Device e**: Always required for presentations (based on historical patterns and `presentation: true`).

## Execution Checklist
1. **Check `presentation: true`**: Confirm device `e` is on (already on).
2. **Check `large_meeting: false`**: Ensure device `d` is off (initially on, needs adjustment).
3. **Check `breakout_groups: false`**: No action needed for devices `a` and `b` (already on).
4. **Final Verification**: Ensure only `a`, `b`, and `e` are on. Call `ready()` if all conditions are met.

## Cautions
- **Device d**: Must be explicitly turned off since `large_meeting: false` and it is initially on.
- **Device a and b**: Left on as they are already in the correct state and not explicitly required for presentation.
- **Device e**: Critical for presentations; ensure it remains on.
- **No other devices**: Should be off unless specified by other attributes (e.g., `training` or `remote_attendees`).

Current observations and environment feedback always override this skill.