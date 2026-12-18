---
name: multi-select-mr08-r03
description: |
  Skill: Device Requirements for Training Sessions with Large Groups and Presentations
---

# Skill: Device Requirements for Training Sessions with Large Groups and Presentations

## Purpose
Configures room devices for training sessions with large groups and presentations, including remote participation when needed.

## When to Use
- When `training = true`, `large_meeting = true`, `presentation = true`, and `remote_attendees = false`.
- When `remote_attendees = true` (uses reusable video conferencing terminal skill).

## Inputs / Expected Context
- A request indicating a training session with large groups, presentations, and potential remote attendees.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal (d)]
2. Enable **door occupancy sign (b)** when `large_meeting = true`.  
3. Enable **projector (c)** and **lectern amplification (e)** when `presentation = true`.  
4. Always enable **main lighting (a)**.  
5. No other devices are required for this configuration.  

## Verification
- Confirm device **d** is enabled via the reuse reference when `remote_attendees = true`.  
- Ensure **b** is enabled when `large_meeting = true`.  
- Confirm **c** and **e** are enabled when `presentation = true`.  
- Verify **a** is always enabled.  

## Constraints / Guardrails
- Only applies when `remote_attendees = true` for **d**.  
- Does not override other device rules tied to different attributes (e.g., `training`, `large_meeting`).  
- The reuse reference ensures **d** is enabled only when explicitly required by `remote_attendees = true`.

## Output
- Devices **a, b, c, e** (and **d** if `remote_attendees = true`) are enabled, configuring the room for training with large groups and presentations.
