# Meeting Device Configuration for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups (breakout_groups = true) and remote attendees (remote_attendees = true), following attribute-driven rules while avoiding assumptions about other devices.

## Possible Strategies
1. Enable main lighting as foundational requirement
2. Activate video conferencing terminal for remote attendees
3. Enable shared whiteboard link for breakout collaboration
4. Confirm room readiness with exact device match

## Retrieved Lessons
- From meeting-attribute-based-device-configuration: Lighting is base requirement, video conferencing for remote attendees, shared whiteboard for breakout groups
- From enable-main-lighting-on-room-ready: Main lighting is foundational for room readiness
- From multi-select-mr07-r11: Shared whiteboard link is needed for breakout scenarios

## Execution Checklist
1. Enable device "a" (Main lighting) using enable_device("a")
2. Enable device "d" (Video conferencing terminal) using enable_device("d") for remote attendees
3. Enable device "f" (Shared whiteboard link) using enable_device("f") for breakout groups
4. Confirm the on-list contains exactly ["a", "d", "f"] before calling ready()

## Cautions
- Do not assume projector (c) or lectern amplification (e) needs without explicit presentation/training attributes
- Avoid enabling decorative/background lighting (x/y) unless explicitly required
- Task fails if extra devices are enabled or required devices are missing

Current observations and environment feedback always override this skill.