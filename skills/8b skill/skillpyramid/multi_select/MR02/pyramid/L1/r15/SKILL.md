---
name: multi-select-mr02-r15
description: |
  Skill: Device Requirements for Training with Presentation and Breakout Groups
---

# Device Requirements for Training with Presentation and Breakout Groups

## Purpose
Configures essential devices for training sessions involving presentations and breakout groups, including lighting management via reusable capabilities.

## When to Use
- When `training` is true
- When `presentation` is true
- When `breakout_groups` is true
- When `large_meeting` is false

## Inputs / Expected Context
- `training` (boolean)
- `presentation` (boolean)
- `breakout_groups` (boolean)
- `large_meeting` (boolean)
- `remote_attendees` (boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: training | provides: main lighting]
2. Enable device `c` (Projector) if `presentation` is true
3. Enable device `e` (Lectern amplification) if `presentation` is true
4. Enable device `f` (Shared whiteboard link) if `breakout_groups` is true
5. Enable device `b` (Door occupancy sign) for training sessions

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill
- Verify devices `c`, `e`, `f`, and `b` are enabled based on conditions
- Ensure no unnecessary devices (e.g., `d`) are included

## Constraints / Guardrails
- Only applies to training sessions with presentations and breakout groups
- Excludes video conferencing (`d`) when `remote_attendees` is false
- Requires explicit conditions for each device beyond the reused lighting capability

## Output
- Main lighting (`a`) enabled via reusable skill
- Projector (`c`), Lectern amplification (`e`), Shared whiteboard link (`f`), and Door occupancy sign (`b`) enabled based on session attributes
