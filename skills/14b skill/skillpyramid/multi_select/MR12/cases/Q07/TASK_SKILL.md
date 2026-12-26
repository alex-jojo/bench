# Training Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure required devices for a training session using attribute-based rules derived from historical data and policy definitions.

## Possible Strategies
1. Always enable main lighting (a) for visibility
2. Enable lectern amplification (e) when training is true
3. Enable video conferencing terminal (d) if remote_attendees is true
4. Enable projector (c) if presentation is true
5. Enable door occupancy sign (b) if large_meeting is true
6. Enable shared whiteboard link (f) if breakout_groups is true

## Retrieved Lessons
- From device-requirement-attributes: Main lighting (a) is always required, and devices are mapped to specific attributes (e.g., e for training, d for remote_attendees)
- From multi-select-mr12-r11: Shared whiteboard link (f) is required for training sessions, but only when breakout_groups is true
- From multi-select-mr12-r05: Main lighting (a) is required for all training sessions, and other devices depend on specific attributes

## Execution Checklist
1. Confirm main lighting (a) is enabled (always required)
2. Enable lectern amplification (e) if training is true
3. Skip projector (c) since presentation is false
4. Skip video conferencing terminal (d) since remote_attendees is false
5. Skip door occupancy sign (b) since large_meeting is false
6. Skip shared whiteboard link (f) since breakout_groups is false
7. Call ready() after enabling required devices

## Cautions
- Do not assume devices are required based on name similarity (e.g., "training" does not directly imply "lectern amplification")
- Verify each device against at most two attributes as per policy rules
- Only enable devices explicitly justified by current attributes
- A failed ready() call may indicate missing or extra devices not identified by attribute checks

Current observations and environment feedback always override this skill.