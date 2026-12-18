# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with breakout groups and large attendees, following policy constraints and attribute-based requirements.

## Possible Strategies
1. Enable main lighting (a) via dedicated skill
2. Activate door occupancy sign (b) for large meetings
3. Enable video conferencing terminal (d) for training or breakout groups
4. Activate lectern amplification (e) for training sessions
5. Enable shared whiteboard link (f) for breakout groups
6. Include projector (c) when presentation is required

## Retrieved Lessons
- **device-requirements-training-breakout**: Requires door occupancy sign (b), video conferencing terminal (d), lectern amplification (e), and shared whiteboard link (f) for training with breakout groups
- **device-requirements-large-meeting**: Mandates projector (c) for presentations and door occupancy sign (b) for large meetings
- **device-requirements-training-remote-breakout**: Confirms video conferencing terminal (d) is required for breakout groups regardless of remote attendance

## Execution Checklist
1. Enable main lighting (a) using main-lighting-enabling skill
2. Enable door occupancy sign (b) because large_meeting is true
3. Enable video conferencing terminal (d) due to training and breakout_groups being true
4. Enable lectern amplification (e) for training sessions
5. Enable shared whiteboard link (f) for breakout groups
6. Enable projector (c) since presentation is true
7. Call ready() to confirm setup

## Cautions
- Do not assume device names imply requirements
- Follow attribute-based conditional logic strictly
- Avoid enabling unnecessary devices like background music (x) or decorative lights (y)
- Verify all required devices are included in the final on-list

Current observations and environment feedback always override this skill.