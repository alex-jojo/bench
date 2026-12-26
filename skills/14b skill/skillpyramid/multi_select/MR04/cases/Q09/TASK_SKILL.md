# Meeting Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for large meetings with training sessions, ensuring compliance with the fixed setup policy.

## Possible Strategies
1. Evaluate attributes (training=true, large_meeting=true) against device-specific rules derived from historical episodes.
2. Enable required devices sequentially based on evidence from retrieved skills.
3. Confirm readiness with the ready() call after all required devices are enabled.

## Retrieved Lessons
- **Training sessions require lectern amplification (e)** as per multi-select-mr04-r09 and multi-select-mr04-r01, even without remote attendees.
- **Large meetings necessitate door occupancy sign (b)** as per multi-select-mr04-r09.
- **Main lighting (a) is always required** for room readiness (multi-select-mr04-r09).
- **Video conferencing terminal (d) is required for training sessions** despite no remote attendees, based on multi-select-mr04-r01's observation.
- Avoid assumptions based on device names (e.g., projector ≠ presentation).

## Execution Checklist
1. Enable **Main lighting (a)** as a baseline requirement.
2. Enable **Door occupancy sign (b)** for large_meeting=true.
3. Enable **Lectern amplification (e)** for training=true.
4. Enable **Video conferencing terminal (d)** for training=true (based on historical evidence).
5. Confirm readiness with ready() after all required devices are enabled.

## Cautions
- Do not assume device requirements based on names (e.g., video conferencing ≠ remote attendees).
- Avoid enabling untested devices (e.g., shared whiteboard link f, background music x) unless explicitly required by evidence.
- Task failure may indicate missing or extra devices; ensure the on-list matches the exact required set.
- Historical episodes suggest that enabling unnecessary devices (e.g., b in some cases) can lead to failure.

Current observations and environment feedback always override this skill.