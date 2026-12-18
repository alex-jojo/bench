---
name: multi-select-mr02-r06
description: |
  Skill: Device Enablement for Training with Presentation in Large In-Person Groups with Reused Main Lighting
---

# Device Enablement for Training with Presentation in Large In-Person Groups

## Purpose
Enables necessary devices for training sessions with presentations in large in-person groups, reusing the main lighting requirement from a dedicated skill.

## When to Use
- When `training` is true
- When `presentation` is true
- When `large_meeting` is true
- When `remote_attendees` is false
- When `breakout_groups` is false

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation requirement (`presentation` boolean)
- Group structure (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting=true, training=true, remote_attendees=true | provides: Main lighting (a)]
2. Enable device `b` (Door occupancy sign) for large in-person meetings
3. If `training` is true and `presentation` is true:
   - Enable device `c` (Projector)
   - Enable device `e` (Lectern amplification)
4. Exclude device `d` (Video conferencing terminal) as `remote_attendees` is false

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill
- Confirm device `b` is enabled for large in-person meetings
- Confirm devices `c` and `e` are enabled for training with presentations
- Ensure device `d` is not enabled when `remote_attendees` is false

## Constraints / Guardrails
- Relies on `main-lighting-required` for consistent lighting requirements
- Only applies to large in-person training sessions with presentations
- Does not handle breakout groups or remote attendees
- Must be combined with other skills for complete device setups

## Output
- Main lighting (a) enabled via shared skill
- Door occupancy sign (b) enabled for large meetings
- Projector (c) and Lectern amplification (e) enabled for training with presentations
