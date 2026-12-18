---
name: multi-select-mr01-r14
description: |
  Provisional Skill: Device Requirements for Training with Remote Attendees and Breakout Groups
---

# Provisional Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

## Purpose
Determines device requirements for training sessions with remote attendees and breakout groups, reusing foundational lighting.

## When to Use
For training sessions with remote attendees (`remote_attendees` = true) and breakout groups (`breakout_groups` = true).

## Inputs / Expected Context
- `remote_attendees` (boolean)
- `breakout_groups` (boolean)
- `presentation` (boolean)
- `large_meeting` (boolean)

## Workflow
[reuse skill: main-lighting | when: always | provides: basic lighting]
1. Enable **Video conferencing terminal (d)** if `remote_attendees` is true.
2. Enable **Shared whiteboard link (f)** if `breakout_groups` is true.
3. Enable **Door occupancy sign (b)** for all training sessions.
4. Exclude **Projector (c)** and **Lectern amplification (e)** when `presentation` is false.
5. Exclude **Decorative lights (y)** in this configuration.

## Verification
Confirm `d`, `f`, `b`, and `a` are enabled. Ensure `c`, `e`, and `y` are excluded.

## Constraints / Guardrails
- Mandatory inclusion of `a` via reuse.
- `c`, `e`, and `y` are excluded under specified conditions.
- Does not apply to non-training scenarios or meetings without remote attendees/breakout groups.

## Output
Device configuration for training sessions with remote attendees and breakout groups, including foundational lighting.
