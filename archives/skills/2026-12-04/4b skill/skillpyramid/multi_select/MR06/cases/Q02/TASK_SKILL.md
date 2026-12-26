# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to ensure devices are on/off based on policy rules.

## Possible Strategies
1. Identify which booking attributes are true.
2. Apply policy rules to determine which devices must be on/off for each attribute pair.
3. Adjust device states to match the target configuration (on devices per rules, off others).
4. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Presentation (true)** requires devices a, b, c (from multi-select-mr06-r09).
- **Breakout_groups (false)** confirms no need for split-group equipment (from multi-select-mr06-r01).
- **Large_meeting (false)** and **training (false)** eliminate remote or training-specific devices (from multi-select-mr06-r09).
- **Remote_attendees (false)** means all attendees are in-person (from multi-select-mr06-r16).

## Execution Checklist
1. Check if `presentation` is true (it is).
2. Confirm `breakout_groups`, `large_meeting`, and `training` are false (they are).
3. Turn off devices not required by any attributes:
   - Device `d`: Not required by any attributes (initially on, should be off).
   - Device `e`: Not required by any attributes (initially on, should be off).
4. Call `ready()` when all required devices (a, b) are on and others are off.

## Cautions
- Only two attributes may influence a device’s state at a time.
- Devices are not required by untested or conflicting attributes.
- Initial states may differ from target, but final states must match policy.
- If devices are already in the correct state, no action is needed.