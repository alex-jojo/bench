# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting room based on booking attributes and initial observation, ensuring all required devices are on and others are off.

## Possible Strategies
Evaluate each device against booking attributes to determine required state, adjust devices sequentially, and confirm readiness.

## Retrieved Lessons
- multi-select-mr04-r04: Breakout group handling patterns for device state evaluation
- multi-select-mr04-r07: Training session device configuration logic
- multi-select-mr04-r15: Room setup state verification procedures

## Execution Checklist
1. Confirm booking attributes: all are false (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Evaluate device requirements based on policy:
   - No attributes are true, so no devices are required to be on
   - All devices currently on (a, b, d, e) should be turned off
3. Turn off each device currently on (a, b, d, e) using set_device
4. Verify final on-list is empty
5. Call ready() to confirm room is ready

## Cautions
- Device catalog details are critical for accurate configuration, but not explicitly provided in current context
- Must rely on observation and policy evaluation rather than device-specific knowledge
- All attributes being false may indicate minimal device requirements

Current observations and environment feedback always override this skill.