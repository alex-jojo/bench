# Device Requirements for Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions based on attribute-based policies and historical setup patterns.

## Possible Strategies
1. Enable main lighting (a) and door occupancy sign (b) as foundational requirements for all training sessions.
2. Check if additional devices are required based on specific attributes, but prioritize the base setup for training.

## Retrieved Lessons
- **device-requirements-training-breakout**: Main lighting (a) and door occupancy sign (b) are always required for training sessions.
- **device-requirements-training-remote-large**: Lectern amplification (e) is required for training sessions with remote attendees or large groups, but not applicable here.
- **device-enablement-training-presentation**: Projector (c) and video conferencing terminal (d) are only required for presentations or remote sessions, which are not active here.

## Execution Checklist
1. **Enable main lighting (a)**: Required for all training sessions to ensure visibility.
2. **Enable door occupancy sign (b)**: Required to indicate room availability for training.
3. **Confirm readiness with ready()**: Final check to ensure only required devices are enabled.

## Cautions
- Avoid enabling devices like projector (c) or video conferencing terminal (d) unless remote_attendees or presentation attributes are true.
- Do not assume additional requirements based on attribute names; follow explicit policy guidance.
- Historical records show training bookings start with all devices off, so ensure no unnecessary devices are enabled.

Current observations and environment feedback always override this skill.