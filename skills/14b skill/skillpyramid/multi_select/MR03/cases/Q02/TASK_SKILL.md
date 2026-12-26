# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings based on organizer-provided attributes using a policy-driven rule set.

## Possible Strategies
Evaluate meeting attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) against the venue's setup policy to determine required devices. Enable each required device sequentially, then confirm readiness.

## Retrieved Lessons
- **attribute-based-device-activation**: Maps attributes to devices using strict policy rules (e.g., projector for `presentation=true`, lectern amplification for `presentation=true` or `training=true`).
- **multi-select-mr03-r10**: Confirms that `projector` (c) and `lectern amplification` (e) are required for `presentation=true` scenarios, even when other attributes are false.

## Execution Checklist
1. **Parse booking attributes**:
   - `presentation`: true
   - `remote_attendees`: false
   - `training`: false
   - `large_meeting`: false
   - `breakout_groups`: false

2. **Map attributes to devices**:
   - **Projector (c)**: Required for `presentation=true`.
   - **Lectern amplification (e)**: Required for `presentation=true` or `training=true` (true here).
   - **Main lighting (a)**: Only required if `large_meeting=true` or as a default (not explicitly required here).
   - **Other devices (b, d, f, x, y)**: Not required based on current attributes.

3. **Enable required devices**:
   - Call `enable_device("c")` (Projector).
   - Call `enable_device("e")` (Lectern amplification).

4. **Confirm readiness**:
   - Call `ready()` once all required devices are enabled.

## Cautions
- Do not assume device requirements based on names (e.g., "main lighting" is not automatically required).
- Verify each `enable_device` call aligns with the venue's policy and current attributes.
- Avoid enabling devices for attributes not explicitly stated in the booking (e.g., no `remote_attendees` means `d` is excluded).

Current observations and environment feedback always override this skill.