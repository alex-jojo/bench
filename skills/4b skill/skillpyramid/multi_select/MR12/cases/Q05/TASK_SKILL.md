# Setup Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a remote attendees booking by adjusting device states according to the policy and booking attributes.

## Possible Strategies
1. Evaluate booking attributes (remote_attendees: true, training: false, large_meeting: false, breakout_groups: false, presentation: false).
2. Identify required devices based on the policy and attribute mappings.
3. Adjust device states to match the target configuration.
4. Confirm readiness by calling `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Remote attendees (true)** require video conferencing systems (device b) to be on.
- **Training (false)** and **large_meeting (false)** rule out training-specific or large-group devices.
- **Breakout groups (false)** confirm no split-group device requirements.
- **Presentation (false)** means no presentation-related devices are needed.
- **Device d** is always on in some scenarios but may be off if not required by attributes.

## Execution Checklist
1. **Device b**: Required for remote attendees. If off, turn on.
2. **Device a**: Not required by current attributes. If on, turn off.
3. **Device x**: Not required by current attributes. If on, turn off.
4. **Device d**: Not required by current attributes. If on, turn off.
5. **Device f**: Not required by current attributes. If on, turn off.

## Cautions
- Initial device states may already match the target. Avoid redundant toggles.
- Verify device catalog mappings for accuracy.
- If all switches start correct, the room can succeed with zero process points.
- Only call `ready()` once when all required devices are on and others are off.

Current observations and environment feedback always override this skill.