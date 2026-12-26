# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups, presentations, and remote attendees.

## Possible Strategies
Evaluate each device requirement based on the booking's attributes (presentation, remote_attendees, breakout_groups) using explicit policy rules rather than intuitive assumptions.

## Retrieved Lessons
- **device-requirement-attributes**: Main lighting is always required. Shared whiteboard link is required for breakout groups. Projector and video conferencing terminal are required for presentations and remote attendees respectively.
- **multi-select-mr12-r06**: Confirmed that video conferencing terminal (d) is required for remote_attendees, and projector (c) for presentation.
- **multi-select-mr12-r01**: Shared whiteboard link (f) is required for breakout_groups.

## Execution Checklist
1. Enable main lighting (a) - always required
2. Enable projector (c) - required when presentation is true
3. Enable video conferencing terminal (d) - required when remote_attendees is true
4. Enable shared whiteboard link (f) - required when breakout_groups is true
5. Confirm no extra devices are enabled
6. Call ready() when all required devices are enabled

## Cautions
- Do not assume devices are required based solely on their names matching attributes
- The policy may require devices for reasons not directly apparent from attribute names
- Must strictly follow the fixed setup policy even if it contradicts intuitive expectations

Current observations and environment feedback always override this skill.