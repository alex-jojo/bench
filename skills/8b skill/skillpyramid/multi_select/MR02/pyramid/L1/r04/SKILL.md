---
name: multi-select-mr02-r04
description: |
  Skill: Device Enablement for Training with Remote Attendees and Presentation
---

# Skill: Device Enablement for Training with Remote Attendees and Presentation  
## Purpose
Provides device configuration for training sessions with remote attendees and presentations, reusing shared lighting requirements.

## When to Use
- When **training = true**
- When **remote_attendees = true**
- When **presentation = true**
- When **large_meeting = true**

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation requirement (`presentation` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting or training or remote_attendees | provides: Main lighting activation for visibility]
2. Enable device `e` (Lectern amplification) for audio support
3. Enable device `c` (Projector) for visual presentations
4. Enable device `d` (Video conferencing terminal) for remote participation
5. Enable device `b` (Door occupancy sign) for access control in large meetings

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill
- Confirm devices `e`, `c`, `d`, and `b` are enabled in the on-list
- No reward is given for enabling devices outside the required setup

## Constraints / Guardrails
- Only applies to the specified meeting contexts
- Does not handle lighting requirements for small meetings or non-training sessions
- Must be combined with other skills for complete device setups
- Assumes `presentation = true` requires `e` and `c` to be enabled

## Output
- Device `a` (Main lighting) enabled for visibility in large meetings, training sessions, or remote attendee scenarios
