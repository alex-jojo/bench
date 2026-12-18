---
name: multi-select-mr02-r11
description: |
  Skill: Device Setup for Large In-Person Meetings with Presentations
---

# Device Setup for Large In-Person Meetings with Presentations

## Purpose
Configures essential devices for large in-person meetings with presentations, leveraging shared lighting requirements.

## When to Use
- When `large_meeting = true`
- When `presentation = true`
- When `remote_attendees = false`
- When `training = false`
- When `breakout_groups = false`

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`presentation` boolean)
- Attendance mode (`remote_attendees` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting=true | provides: main lighting]
2. Enable device `b` (Door occupancy sign) to indicate room status for large groups.
3. Enable device `c` (Projector) when a presentation is planned.
4. Enable device `e` (Lectern amplification) for presentations in large groups.

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill.
- Verify devices `b`, `c`, and `e` are enabled in the on-list.
- Ensure no unnecessary devices (e.g., `d`, `f`, `y`) are included.

## Constraints / Guardrails
- Only applies to large in-person meetings with presentations.
- Excludes remote attendees and training sessions.
- Must be combined with other skills for full device setups.

## Output
- Main lighting (`a`), door occupancy sign (`b`), projector (`c`), and lectern amplification (`e`) enabled for large meetings with presentations.
