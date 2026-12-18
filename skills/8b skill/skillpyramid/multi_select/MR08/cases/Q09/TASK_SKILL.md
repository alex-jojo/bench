# Device Requirements for Training with Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with large meetings based on attribute-driven policies, ensuring only required devices are enabled.

## Possible Strategies
1. Enable main lighting (a) for visibility in large meetings
2. Activate door occupancy sign (b) to manage room access for large groups
3. Enable lectern amplification (e) for audio clarity in training sessions
4. Exclude projector (c), shared whiteboard link (f), background music (x), and decorative lights (y) based on attribute interactions

## Retrieved Lessons
- From device-requirements-training-breakout-large: Enable a, b, e for training and large meetings
- From multi-select-mr08-r15: Exclude x and y as their inclusion caused task failure
- From device-requirements-for-training-with-remote-attendees-and-large-groups: Confirm a, b, e requirements for large training sessions

## Execution Checklist
- [ENABLE_DEVICE] a (Main lighting) - Required for large meetings
- [ENABLE_DEVICE] b (Door occupancy sign) - Required for large meetings
- [ENABLE_DEVICE] e (Lectern amplification) - Required for training sessions
- [READY] Confirm room readiness with final device list

## Cautions
- Avoid enabling projector (c) or shared whiteboard link (f) as presentation is false and breakout groups are false
- Ensure background music (x) and decorative lights (y) remain disabled to prevent task failure
- Verify no unnecessary devices are included in the final on-list

Current observations and environment feedback always override this skill.