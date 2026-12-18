---
name: multi-select-mr02-r05
description: |
  Device Requirements for Training with Remote Attendees and Presentation (reusing main lighting skill)
---

# Device Requirements for Training with Remote Attendees and Presentation  

## Purpose
Configures essential devices for training sessions with remote attendees and presentations, reusing main lighting requirements from a shared skill.

## When to Use
- When `training` is true
- When `remote_attendees` is true
- When `presentation` is true
- For small meetings with no breakout groups

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation status (`presentation` boolean)
- Breakout group status (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: training or remote_attendees or large_meeting | provides: main lighting]
2. Enable device `c` (Projector) when `presentation` is true
3. Enable device `d` (Video conferencing terminal) when `remote_attendees` is true
4. Always enable device `b` (Door occupancy sign) as a standard setup component

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill
- Verify device `c` is enabled when `presentation` is true
- Confirm device `d` is enabled when `remote_attendees` is true
- Ensure device `b` is always enabled

## Constraints / Guardrails
- Only applies to training sessions with remote attendees and presentations
- Excludes breakout groups and large meetings (handled by other skills)
- Requires combination with main-lighting-required for complete lighting setup

## Output
- Main lighting enabled for visibility in training sessions
- Projector active for presentations
- Video conferencing terminal available for remote participants
- Door occupancy sign displayed as standard setup
