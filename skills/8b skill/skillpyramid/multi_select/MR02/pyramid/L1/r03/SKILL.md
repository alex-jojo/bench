---
name: multi-select-mr02-r03
description: |
  Skill: Device Requirements for Training Sessions with In-Person Attendance and Presentations using main lighting requirement
---

# Device Requirements for Training Sessions with In-Person Attendance and Presentations  
## Purpose
Ensures appropriate devices are enabled for training sessions with in-person attendance and presentations, leveraging reusable lighting requirements.

## When to Use
- When `training = true`
- When `presentation = true`
- When `remote_attendees = false`
- For small groups (`large_meeting = false`) with no breakout groups (`breakout_groups = false`)

## Inputs / Expected Context
- Session type (`training` boolean)
- Presentation status (`presentation` boolean)
- Attendance mode (`remote_attendees` boolean)
- Meeting size (`large_meeting` boolean)
- Breakout group status (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: training = true | provides: Main lighting (a)]
2. Enable device `c` (Projector) for training sessions with presentations (`training = true` and `presentation = true`)
3. Enable device `b` (Door occupancy sign) when attendees are in-person (`remote_attendees = false`)

## Verification
- Confirm device `c` (Projector) is enabled in the on-list
- Confirm device `b` (Door occupancy sign) is enabled in the on-list
- Verify main lighting (a) is enabled via the reused skill

## Constraints / Guardrails
- Only applies to training sessions with in-person attendance
- Does not handle lighting requirements for non-training sessions
- Must be combined with other skills for complete device setups

## Output
- Devices `c` (Projector), `b` (Door occupancy sign), and `a` (Main lighting) enabled for training sessions with in-person presentations
