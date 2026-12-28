# Setup Meeting Room with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room when no specific flags (presentation, remote_attendees, training, large_meeting, breakout_groups) are active. No devices are required under these conditions.

## Possible Strategies
- Evaluate all five attributes. Since they are all false, no devices are required.
- Follow the venue's fixed setup policy for "no active flags" scenarios.
- Confirm room readiness with `ready()` without enabling any devices.

## Retrieved Lessons
- **multi-select-mr09-r20**: Confirms that no devices are required when all attributes are false.
- **multi-select-mr09-r01**: Highlights that remote_attendees=false and no training/presentation rules out certain devices.
- **multi-select-mr09-r06**: Emphasizes that no breakout groups or large meetings mean no special equipment is needed.
- **multi-select-mr09-r02**: Rules out door signs and amplification for small groups with no presentation.

## Execution Checklist
- Check all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). All are false.
- No devices are required under these conditions.
- Call `ready()` without enabling any devices.

## Cautions
- This skill assumes no attributes are active. If any attribute is true, devices may be required.
- Always confirm room readiness with `ready()` after enabling devices.
- Do not enable devices unless explicitly required by the policy or attributes.