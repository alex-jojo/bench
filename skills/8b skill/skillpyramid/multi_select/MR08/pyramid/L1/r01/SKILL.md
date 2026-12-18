---
name: device-requirements-for-training-with-remote-attendees-and-large-groups
description: |
  Skill that delegates video conferencing setup for remote attendees and includes task-specific device requirements for training and large meetings.
---

# Device Requirements for Training with Remote Attendees and Large Groups

## Purpose
Enables the video conferencing terminal for remote attendees and includes task-specific device requirements for training and large meetings.

## When to Use
- When `remote_attendees = true`, `training = true`, and `large_meeting = true`.

## Inputs / Expected Context
- A request indicating remote attendees, training sessions, and large groups.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables video conferencing terminal (d)]
2. Enable **main lighting (a)** for visibility in large meetings.
3. Enable **door occupancy sign (b)** to manage room access for large groups.
4. Enable **lectern amplification (e)** for training sessions.
5. Exclude **projector (c)** and **shared whiteboard link (f)** due to `presentation = false` and `breakout_groups = false`.
6. Do not enable **background music (x)** or **decorative lights (y)** unless explicitly required.

## Verification
- Confirm device `d` is enabled via the reuse reference.
- Ensure `a`, `b`, and `e` are enabled for training and large meetings.
- Verify `c`, `f`, `x`, and `y` remain disabled.

## Constraints / Guardrails
- Only applies when `remote_attendees`, `training`, and `large_meeting` are true.
- Does not override other device rules tied to different attributes (e.g., `presentation`, `breakout_groups`).

## Output
- Devices `d`, `a`, and `b` are enabled for remote attendees, training, and large meetings.
- Devices `c`, `f`, `x`, and `y` remain disabled based on task attributes.
