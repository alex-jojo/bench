# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configures essential devices for training sessions with large in-person attendance based on attribute-based policy evaluation.

## Possible Strategies
1. Enable main lighting for visibility in training sessions
2. Activate door occupancy sign for large group visibility
3. Enable lectern amplification for audio support in training sessions
4. Exclude video conferencing terminal for in-person-only attendance
5. Avoid whiteboard links without breakout group requirements

## Retrieved Lessons
- Main lighting (a) is required for training sessions and large meetings
- Door occupancy sign (b) is required for large in-person meetings
- Lectern amplification (e) is required for training sessions
- Video conferencing terminal (d) is excluded when remote attendees are false
- Shared whiteboard link (f) is not required without breakout groups

## Execution Checklist
1. Enable device `a` (Main lighting) for training and large meeting visibility
2. Enable device `b` (Door occupancy sign) for large in-person attendance
3. Enable device `e` (Lectern amplification) for training audio support
4. Confirm no other devices are enabled (exclude d and f)
5. Call `ready()` to finalize configuration

## Cautions
- Do not enable video conferencing terminal (d) for in-person-only sessions
- Avoid adding unnecessary devices beyond the required three
- Verify all required devices are enabled before final confirmation
- This configuration assumes no presentation or remote attendees

Current observations and environment feedback always override this skill.