# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees based on booking attributes and venue policy

## Possible Strategies
1. Enable foundational lighting/occupancy devices (a, b) as prerequisite
2. Add video conferencing terminal (d) for remote attendees
3. Confirm readiness with final check

## Retrieved Lessons
- Remote attendees require video conferencing terminal (d) per multiple skills
- Foundational lighting (a) and door sign (b) are always required
- No presentation, training, or breakout groups in this booking
- Avoid enabling non-essential devices like projector (c) or whiteboard (f)

## Execution Checklist
1. Enable main lighting (a) - Required for all meetings
2. Enable door occupancy sign (b) - Required for all meetings
3. Enable video conferencing terminal (d) - Required for remote attendees
4. Call ready() to confirm setup

## Cautions
- Do not enable projector (c) without presentation attribute
- Avoid adding lectern amplification (e) for non-training sessions
- Ensure all required devices are enabled before final confirmation
- Follow strict fixed setup policy without assumptions

Current observations and environment feedback always override this skill.