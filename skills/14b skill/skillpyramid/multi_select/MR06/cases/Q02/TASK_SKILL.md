# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device enablement for meeting rooms based on booking attributes (presentation, remote_attendees, training, etc.) using attribute-to-device mappings.

## Possible Strategies
1. Use the `device-enablement-attributes` skill to determine required devices based on booking attributes.
2. Enable devices sequentially following the attribute-driven rules.
3. Confirm room readiness with `ready()` when the on-list matches required devices.

## Retrieved Lessons
- **device-enablement-attributes** provides atomic device enablement based on booking attributes (e.g., `presentation` → `c` (Projector)).
- **multi-select-mr06-r19** shows that large meetings with breakout groups and presentations require `a`, `b`, `c`, and `f`, but this does not apply here since `large_meeting` and `breakout_groups` are false.
- **multi-select-mr06-r05** confirms that device enablement should be strictly attribute-driven, avoiding assumptions based on device names.

## Execution Checklist
1. **Evaluate booking attributes**: 
   - `presentation` is true → enable `c` (Projector).
   - All other attributes (`remote_attendees`, `training`, `large_meeting`, `breakout_groups`) are false → no additional devices required.
2. **Enable required devices**:
   - Use `enable_device("c")` to activate the projector.
   - Do not enable any other devices (e.g., `d`, `f`, `a`, `b`, `e`) as their corresponding attributes are false.
3. **Confirm readiness**:
   - Call `ready()` only after the on-list contains exactly `["c"]`.

## Cautions
- Avoid enabling devices based on intuitive assumptions (e.g., assuming lighting is always needed for presentations).
- Verify that no extra devices are enabled beyond those required by the current attributes.
- The venue's policy may override expected device requirements, so strictly follow attribute-to-device mappings.

Current observations and environment feedback always override this skill.