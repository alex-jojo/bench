# Room Setup for Training and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session with a large group by adjusting device states based on booking attributes (training: true, large_meeting: true, breakout_groups: false).

## Possible Strategies
1. Identify devices required for training and large meeting
2. Adjust device states to match policy requirements
3. Verify all devices are correctly configured

## Retrieved Lessons
- **Training (true)** requires devices **a** (projector/microphone) and **b** (audio equipment) to be on.
- **Large meeting (true)** requires devices **d** and **e** (remote access devices) to be on when remote_attendees is true, but since remote_attendees is false, this may not apply directly.
- **Breakout_groups (false)** rules out device **y** being required, so it should be off.
- **Device f** is explicitly turned off in this configuration, confirming it is never required.

## Execution Checklist
1. **Device a**: If off, turn on (required for training).
2. **Device b**: If off, turn on (required for training).
3. **Device d**: If off, turn on (required for large meeting, though remote_attendees is false).
4. **Device f**: If on, turn off (not required in this configuration).
5. **Device y**: If on, turn off (not required due to breakout_groups: false).
6. Call `ready()` once all devices are correctly configured.

## Cautions
- Avoid over-configuring with unnecessary devices (e.g., device f is not required here).
- Verify initial device states before adjustments.
- Ensure only required devices are modified. If all switches start correct, call `ready()` immediately.
- Current observations and environment feedback always override this skill.