# Training Room Setup Skill

This skill provides a structured approach to enable essential devices for training sessions based on profile attributes and historical setup policies. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable the correct devices for a training session with no breakout groups, remote attendees, or presentations while following the venue's fixed setup policy.

## Possible Strategies
1. Enable main lighting (a) for visibility as required by training sessions
2. Activate door occupancy sign (b) to indicate room usage
3. Enable lectern amplification (e) for audio support in training sessions
4. Confirm room readiness with the final status check

## Retrieved Lessons
- Main lighting (a) is always required for training sessions (from main-lighting-required)
- Door occupancy sign (b) is required for visibility in training contexts (from device-requirements-training-breakout)
- Lectern amplification (e) should be enabled for training sessions (from device-requirements-training-breakout)
- Projector (c) and video conferencing terminal (d) are not needed when remote_attendees and presentation are false

## Execution Checklist
1. Enable device `a` (Main lighting) for visibility in training sessions
2. Enable device `b` (Door occupancy sign) to indicate room usage
3. Enable device `e` (Lectern amplification) for audio support
4. Call `ready()` to confirm room readiness

## Cautions
- Do not enable devices for remote attendees or presentations when attributes are false
- Verify all enabled devices align with training-specific policies
- Avoid enabling projector (c) or video conferencing terminal (d) when not required
- Ensure no extra devices are enabled beyond the required setup

Current observations and environment feedback always override this skill.