---
name: multi-select-mr02-r01
description: |
  Skill: Device Setup for Large Meetings with Remote Attendees and Presentations
---

# Device Setup for Large Meetings with Remote Attendees and Presentations

## Purpose
Configures essential devices for large meetings with remote participants and presentations, leveraging reusable lighting requirements.

## When to Use
- When `large_meeting` is true
- When `remote_attendees` is true
- When `presentation` is true (via implicit requirement for projector)

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation requirement (`presentation` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting or training or remote_attendees | provides: main lighting]
2. Enable `c` (Projector) for presentations
3. Enable `d` (Video conferencing terminal) for remote attendees
4. Enable `b` (Door occupancy sign) for large group management
5. Enable `e` (Lectern amplification) for clear audio during presentations

## Verification
- Confirm device `a` is enabled via the reused skill
- Verify `c`, `d`, `b`, and `e` are enabled in the on-list
- Ensure no extraneous devices are present

## Constraints / Guardrails
- Lighting is delegated to the specialized skill
- Does not handle breakout groups or collaboration tools
- Must be combined with other skills for full configuration

## Output
- Main lighting enabled for visibility in large meetings, training sessions, or remote sessions
- Projector, video conferencing terminal, door sign, and lectern amplification activated for presentations and remote participation
