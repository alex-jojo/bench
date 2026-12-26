# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with remote attendees, breakout groups, and large meetings using attribute-based rules.

## Possible Strategies
1. Use attribute-to-device mappings from reference material
2. Enable main lighting always
3. Enable door occupancy sign for large meetings
4. Enable video conferencing terminal for remote attendees
5. Enable shared whiteboard link for breakout groups
6. Enable lectern amplification for training sessions

## Retrieved Lessons
- From "device-requirement-attributes": Main lighting (a) is always required. Shared whiteboard link (f) is needed for breakout groups. Lectern amplification (e) is required for training.
- From "multi-select-mr12-r11": Training sessions require shared whiteboard link (f) even though it's not named explicitly for training.
- From "multi-select-mr12-r20": Large meetings require door occupancy sign (b) and main lighting (a).

## Execution Checklist
1. Enable main lighting (a) - always required
2. Enable door occupancy sign (b) - when large_meeting is true
3. Enable video conferencing terminal (d) - when remote_attendees is true
4. Enable shared whiteboard link (f) - when breakout_groups is true
5. Enable lectern amplification (e) - when training is true
6. Confirm no extra devices are enabled
7. Call ready() when all required devices are enabled

## Cautions
- Do not assume device necessity based on name alone (e.g., "projector" is not required here)
- Verify all required devices are included without extras
- Use only the provided catalog IDs (a-y)
- Training sessions may require shared whiteboard link (f) even though it's not explicitly named for training
- Large meetings require door occupancy sign (b) even though it's not explicitly named for large groups

Current observations and environment feedback always override this skill.