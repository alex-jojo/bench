# Room Setup for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with remote attendees, ensuring devices are on/off according to the venue's fixed policy and booking attributes.

## Possible Strategies
1. Identify required devices based on booking attributes (remote_attendees: true).
2. Validate current device states against policy requirements.
3. Adjust devices sequentially to match the target configuration.
4. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **remote_attendees: true** requires devices `d` and `e` to be on (multi-select-mr08-r10, multi-select-mr08-r06).
- **x** must be on when remote_attendees is true (multi-select-mr08-r10).
- **a** is not required in this booking (training: false, presentation: false) and should be off (multi-select-mr08-r06, multi-select-mr08-r14).

## Execution Checklist
1. **Check device `d`**: If off, set to `true` using `set_device("d", true)`.
2. **Check device `e`**: If off, set to `true` using `set_device("e", true)`.
3. **Check device `a`**: If on, set to `false` using `set_device("a", false)`.
4. **Confirm readiness**: Call `ready()` once all adjustments are complete.

## Cautions
- Initial device states may already match the target configuration; avoid unnecessary toggles.
- Only adjust devices explicitly required by the policy (e.g., `d`, `e`, `x`).
- If all switches start correct, the room can succeed with zero process points.
- Ensure `ready()` is called only once at the end.

Current observations and environment feedback always override this skill.