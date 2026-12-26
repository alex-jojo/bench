# Training Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session using attribute-based rules, ensuring all required devices are on and others are off.

## Possible Strategies
Use the "training" attribute to determine device states, adjusting switches one at a time while verifying changes, then confirm readiness.

## Retrieved Lessons
- **attribute-based-device-configuration**: Use up to two booking attributes to determine device states. For example, when `training: true` and `breakout_groups: false`, devices `a` and `b` should be on, and device `f` should be off.
- **multi-select-mr07-r13**: When `training: true` and `breakout_groups: false`, devices `a` and `b` are required, while `f` and `y` should be off if `remote_attendees: false`.

## Execution Checklist
1. **Evaluate device requirements** based on `training: true` and other booking attributes (`remote_attendees: false`, `breakout_groups: false`).
   - Devices `a` and `b` must be **on** (per `training: true`).
   - Device `f` must be **off** (per `training: true` and `breakout_groups: false`).
   - Device `y` must be **off** (per `remote_attendees: false`).
2. **Adjust switches** one at a time:
   - If `a` is off, turn it on.
   - If `b` is off, turn it on.
   - If `f` is on, turn it off.
   - If `y` is on, turn it off.
3. **Verify** that all required devices (`a`, `b`) are on and all excluded devices (`f`, `y`) are off.
4. **Call `ready()`** when all devices are in the correct state.

## Cautions
- Policy rules are not explicitly defined; assumptions about device functions may be incorrect.
- Avoid changing devices that are already in the correct state.
- Limited to 12 tool calls.

Current observations and environment feedback always override this skill.