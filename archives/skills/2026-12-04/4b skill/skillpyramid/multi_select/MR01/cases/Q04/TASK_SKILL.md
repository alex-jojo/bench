# Room Setup for Breakout, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a breakout session with presentation and remote attendees by applying device policies based on booking attributes.

## Possible Strategies
1. **Evaluate device requirements** based on breakout_groups, presentation, and remote_attendees.
2. **Adjust devices** to match policy requirements.
3. **Verify** all required devices are on and non-essential devices are off.

## Retrieved Lessons
- **Breakout groups (true)** require devices `d` and `e` to be on (already satisfied).
- **Presentation (true)** requires device `a` to be on (already satisfied).
- **Remote attendees (true)** may require device `c` to be on (initially off).
- **Training (false)** and **large_meeting (false)** do not affect device states.

## Execution Checklist
1. **Check device `c`:** Required by remote_attendees and breakout_groups. Turn it on if off.
2. **Verify all required devices are on:** `a`, `b`, `c`, `d`, `e`.
3. **Ensure no other devices are on:** Only required devices should be active.
4. **Call `ready()`** once all devices are correctly configured.

## Cautions
- Initial device states may already match requirements; always verify before calling `ready()`.
- If `c` is not required, it may be a leftover from previous setups or unrelated to the current booking.
- Only adjust devices based on the five attributes (presentation, remote_attendees, breakout_groups, training, large_meeting).

Current observations and environment feedback always override this skill.