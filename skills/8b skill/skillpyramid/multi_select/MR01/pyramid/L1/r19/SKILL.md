---
name: device-requirements-for-large-meetings
description: |
  Manages device setup for large meetings with remote attendees and presentations
---

# Device Requirements for Large Meetings

## Purpose
Configures essential devices for large meetings with remote participation and presentations, including reusable components for training sessions.

## When to Use
- Large meetings (`large_meeting = true`)
- Remote attendees (`remote_attendees = true`)
- Presentations (`presentation = true`)
- **Training sessions (`training = true`)** via reuse of specialized audio support

## Inputs / Expected Context
- `large_meeting`, `remote_attendees`, `presentation` flags
- `training` flag for activation of audio support
- No dependency on `breakout_groups` or `decorative` elements

## Workflow
[reuse skill: main-lighting | when: always | provides: main lighting]

1. **Main Lighting (a)**: [reuse skill: main-lighting | when: always | provides: main lighting]
2. **Video Conferencing Terminal (d)**: Required when `remote_attendees` is true
3. **Projector (c)**: Required when `presentation` is true
4. **Door Occupancy Sign (b)**: Required when `large_meeting` is true
5. **Lectern Amplification (e)**: Handled by dedicated training audio skill when `training = true`
6. **Shared Whiteboard Link (f)** and **Decorative Lights (y)**: Not required in this scenario

## Verification
Confirm:
- Main lighting (a) is active
- Video conferencing terminal (d) is enabled for remote access
- Projector (c) is active for presentations
- Door occupancy sign (b) is visible for large groups
- Lectern amplification (e) is active via training audio skill when `training = true`

## Constraints / Guardrails
- Mandatory for large meetings with remote access and presentations
- Training audio support is delegated to specialized skill
- Background music (x) and breakout group devices remain untested
- Decorative elements (y) and whiteboard links (f) are excluded by policy

## Output
Ready room configuration with: a, d, c, b, and e (via training skill) when applicable
