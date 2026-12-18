# Meeting Room Device Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and enable the required devices for a meeting room setup based on the provided attributes and venue policy, then confirm room readiness.

## Possible Strategies
1. Evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Apply the venue's fixed setup policy to determine device requirements
3. Enable devices one at a time using enable_device()
4. Confirm room readiness with ready()

## Retrieved Lessons
- **large-meeting-foundational-devices**: Core requirements for large meetings (a, b)
- **multi-select-mr09-r06**: Training with breakout groups requires d
- **device-requirements-training-presentation-remote**: Training/presentation/remote setups require c, d, e
- **multi-select-mr09-r01**: Remote attendees require d

## Execution Checklist
1. **Check attributes**: All attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false
2. **No attribute triggers**: Since all attributes are false, no special requirements apply
3. **Base policy**: The venue uses a fixed setup policy requiring devices based on attributes
4. **No devices needed**: With no active flags, no devices are required
5. **Confirm readiness**: Call ready() to finalize setup

## Cautions
- Policy may differ from expectations
- Device requirements are strictly attribute-dependent
- No device is required by default
- Ensure no unnecessary devices are enabled

Current observations and environment feedback always override this skill.