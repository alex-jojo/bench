# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices based on booking attributes: breakout groups, presentation, and remote attendees. Ensure all required devices are on and others are off.

## Possible Strategies
1. Identify devices required by booking attributes (presentation, remote_attendees, breakout_groups).
2. Adjust devices to match the policy: on for required attributes, off for unrequired ones.
3. Confirm room readiness by calling `ready()` after all adjustments.

## Retrieved Lessons
- **Presentation (true)** requires device `d` (projector/screen).
- **Remote attendees (true)** requires devices `a` and `b` (remote access).
- **Breakout groups (true)** requires devices `a`, `b`, and `f` (collaboration tools).
- **Training (false)** and **large_meeting (false)** do not require additional devices.
- **Device `c`** is not required by any attribute and should be off.

## Execution Checklist
1. **Check device `c`**: If on, turn it off.
2. **Check device `f`**: If on, turn it off.
3. **Check device `e`**: If off, turn it on.
4. **Call `ready()`** after all adjustments.

## Cautions
- Device catalog not provided; assumptions about attribute-device mappings may need adjustment.
- If `e` is required by an untested attribute (e.g., breakout_groups), verify its necessity.
- Always confirm the final on-list matches the policy requirements before calling `ready()`.

Current observations and environment feedback always override this skill.