---
name: multi-select-mr02-r07
description: |
  Provisional Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups
---

# Provisional Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

## Purpose
Provides device requirements for large meetings with remote attendees, presentations, and breakout groups by reusing standardized lighting configuration.

## When to Use
- When `large_meeting` is true
- When `remote_attendees` is true
- When `presentation` is true
- When `breakout_groups` is true

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation status (`presentation` boolean)
- Group configuration (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting or training or remote_attendees | provides: Main lighting activation for visibility]
2. Enable `c` (Projector) for presentations (presentation = true)
3. Enable `d` (Video conferencing terminal) for remote attendees (remote_attendees = true)
4. Enable `f` (Shared whiteboard link) for breakout groups (breakout_groups = true)
5. Optionally enable `e` (Lectern amplification) if needed, though its necessity remains unconfirmed

## Verification
- Confirm device `a` is enabled via the reused skill
- Verify `c`, `d`, and `f` are enabled for their respective conditions
- Monitor task success metrics to assess `e`'s necessity

## Constraints / Guardrails
- Lighting configuration is delegated to the main-lighting-required skill
- Does not apply to training sessions (training = false) or small meetings (large_meeting = false)
- Must be combined with other skills for complete device setups
- `e` (Lectern amplification) remains an unconfirmed optional device

## Output
- Main lighting (a) enabled via standardized skill
- Projector (c), Video conferencing terminal (d), and Shared whiteboard link (f) enabled for their respective requirements
- Optional Lectern amplification (e) available if needed
