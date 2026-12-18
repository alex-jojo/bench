# Device Configuration for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions based on attribute-driven policies, ensuring only required devices are enabled.

## Possible Strategies
1. Evaluate training session attributes (presentation, remote_attendees, large_meeting, breakout_groups)
2. Apply device selection rules from policy and reference material
3. Enable required devices one at a time
4. Confirm room readiness with final check

## Retrieved Lessons
- **Training sessions** require foundational devices even without large_meeting attributes.
- **Video conferencing terminal (d)** is required for remote_attendees, but this is false.
- **Lectern amplification (e)** is required for training sessions regardless of other attributes.
- **Main lighting (a)** and **door occupancy sign (b)** are always required for training setups.

## Execution Checklist
1. **Check training status**: Confirm `training = true` (already satisfied).
2. **Enable main lighting (a)**: Required for all training sessions.
3. **Enable door occupancy sign (b)**: Required for all training sessions.
4. **Enable lectern amplification (e)**: Required for audio during training.
5. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Avoid enabling devices not explicitly required by attributes (e.g., projector, whiteboard).
- Do not assume device necessity based solely on name matching.
- Verify the on-list is empty before calling ready() if no devices are required.
- Training sessions may require additional devices not covered by this skill.

Current observations and environment feedback always override this skill.