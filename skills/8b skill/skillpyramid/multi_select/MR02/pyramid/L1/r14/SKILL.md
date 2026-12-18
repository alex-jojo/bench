---
name: multi-select-mr02-r14
description: |
  Skill: Device Configuration for Large Meetings with Remote Attendees and Breakout Groups
---

# Device Configuration for Large Meetings with Remote Attendees and Breakout Groups

## Purpose
Provides device setup for large meetings with remote attendees and breakout groups, leveraging reusable components for lighting and connectivity.

## When to Use
- When `large_meeting` is true
- When `remote_attendees` is true
- When `breakout_groups` is true

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Attendance mode (`remote_attendees` boolean)
- Group structure (`breakout_groups` boolean)

## Workflow
[reuse skill: main-lighting-required | when: large_meeting=true, remote_attendees=true, or training=true | provides: main lighting (a)]
1. Enable device `b` (Door occupancy sign) to indicate room status
2. Enable device `d` (Video conferencing terminal) for remote connectivity
3. Enable device `f` (Shared whiteboard link) for breakout group collaboration
4. Enable device `e` (Lectern amplification) for audio support in large groups

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill
- Verify devices `b`, `d`, `f`, and `e` are enabled in the on-list
- No reward is given for enabling devices outside the required setup

## Constraints / Guardrails
- Requires main lighting through the shared skill for visibility
- Assumes door occupancy sign is needed for large meetings
- Maintains distinct handling of lectern amplification for large groups
- Must be combined with other skills for complete device setups

## Output
- Complete device setup for large meetings with remote attendees and breakout groups, including main lighting, connectivity, and collaboration tools
