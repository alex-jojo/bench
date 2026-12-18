---
name: device-configuration-for-training-with-remote-attendees-and-breakout-groups
description: |
  Configures devices for training sessions with remote attendees and breakout groups by reusing the video conferencing terminal skill.
---

# Device Configuration for Training with Remote Attendees and Breakout Groups

## Purpose
Configures room devices for training sessions with remote attendees and breakout groups by reusing the video conferencing terminal skill.

## When to Use
- When `training = true`, `remote_attendees = true`, and `breakout_groups = true`.

## Inputs / Expected Context
- A request indicating a training session (`training = true`) with remote attendees (`remote_attendees = true`) and breakout groups (`breakout_groups = true`).

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video Conferencing Terminal (d)]
2. Enable **Door Occupancy Sign (b)** as it is always required.
3. Enable **Shared Whiteboard Link (f)** when `breakout_groups = true`.
4. If `presentation = true` and the video conferencing terminal (d) is not enabled, enable **Projector (c)** or **Lectern Amplification (e)**. (Note: This rule is conditional on the video conferencing terminal not being enabled, which is already handled by the reuse skill.)

## Verification
- Confirm the **Door Occupancy Sign (b)** is always enabled.
- Verify the **Video Conferencing Terminal (d)** is enabled via the reuse skill when `remote_attendees = true`.
- Ensure **Shared Whiteboard Link (f)** is enabled when `breakout_groups = true`.
- Check that **Projector (c)** or **Lectern Amplification (e)** is enabled only if `presentation = true` and the video conferencing terminal is not active.

## Constraints / Guardrails
- The **Video Conferencing Terminal (d)** is exclusively managed by the `video-conferencing-terminal-for-remote-attendees` skill.
- **Projector (c)** and **Lectern Amplification (e)** should not be enabled if the video conferencing terminal (d) is already active.
- This skill does not handle **Background Music (x)** or **Decorative Lights (y)**, as they are not required for this configuration.

## Output
- A device list containing **Door Occupancy Sign (b)**, **Video Conferencing Terminal (d)**, and **Shared Whiteboard Link (f)** when applicable, with conditional support for **Projector (c)** or **Lectern Amplification (e)** based on presentation needs.
