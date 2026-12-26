# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups, presentations, and remote attendees based on attribute-driven rules.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Enable projector (c) for presentations
3. Enable shared whiteboard link (f) for breakout groups
4. Verify no other devices are required based on attribute combinations

## Retrieved Lessons
- From enable-video-conferencing-for-remote-attendees: Device d is required when remote_attendees = true
- From multi-select-mr10-r03: Shared whiteboard (f) is required when breakout_groups = true
- From multi-select-mr10-r04: Projector (c) is required when presentation = true

## Execution Checklist
1. Confirm remote_attendees = true → enable device d
2. Confirm presentation = true → enable device c
3. Confirm breakout_groups = true → enable device f
4. Verify no other attributes (training, large_meeting) require additional devices
5. Call ready() when all required devices are enabled

## Cautions
- Do not assume device requirements based on device names alone
- Verify against historical records showing training bookings start with all devices off
- Avoid enabling unnecessary devices as they consume calls and risk failure
- Only enable devices based on up to two attributes as per policy

Current observations and environment feedback always override this skill.