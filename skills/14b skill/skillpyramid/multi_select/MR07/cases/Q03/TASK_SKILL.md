# Meeting Device Configuration for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations using attribute-driven rules while avoiding non-essential components.

## Possible Strategies
1. Activate foundational lighting as baseline requirement
2. Enable projector for presentation needs
3. Enable shared whiteboard for breakout groups
4. Verify no extraneous devices are enabled

## Retrieved Lessons
- From `meeting-attribute-based-device-configuration`: Presentation triggers projector (c) and shared whiteboard (f) when breakout groups are present
- From `enable-main-lighting-on-room-ready`: Main lighting (a) is foundational for all meeting types
- From `multi-select-mr07-r15`: Breakout groups require shared whiteboard (f) regardless of training status

## Execution Checklist
1. Enable device "a" (Main lighting) as foundational requirement
2. Enable device "c" (Projector) for presentation needs
3. Enable device "f" (Shared whiteboard link) for breakout groups
4. Confirm the on-list contains exactly ["a", "c", "f"] before calling ready()
5. Avoid enabling video conferencing (d), lectern amplification (e), door occupancy (b), background music (x), or decorative lights (y) as they are not triggered by current attributes

## Cautions
- Do not assume video conferencing needed without remote_attendees=true
- Avoid decorative/background devices unless explicitly requested
- Verify device requirements through attribute combinations, not device names alone
- Task fails if extra devices are enabled or required devices are missing

Current observations and environment feedback always override this skill.