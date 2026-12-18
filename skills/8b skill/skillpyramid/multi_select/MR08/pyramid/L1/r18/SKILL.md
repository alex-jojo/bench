---
name: multi-select-mr08-r18
description: |
  Skill for enabling devices in training sessions with remote attendees and presentation requirements
---

# Device Enablement for Training with Remote Attendees and Presentation

## Purpose
Enables the necessary devices for training sessions that include remote attendees and presentations, ensuring proper lighting, audio, and visual equipment.

## When to Use
- When `training` is true
- When `remote_attendees` is true
- When `presentation` is true
- When `breakout_groups` is false

## Inputs / Expected Context
- A request indicating:  
  - "This is a training session" (`training = true`)  
  - "Some people will join remotely" (`remote_attendees = true`)  
  - "We'll have a presentation" (`presentation = true`)  
  - "We'll stay together as one group" (`breakout_groups = false`)

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video Conferencing Terminal]  
2. Enable device **a** (Main lighting)  
3. Enable device **e** (Lectern amplification)  
4. Enable device **c** (Projector)  
5. Enable device **b** (Door occupancy sign)  

## Verification
- Confirm device **d** (Video Conferencing Terminal) is enabled via the reuse reference when `remote_attendees` is true.  
- Ensure devices **a, e, c, b** are enabled as part of the workflow.  
- Validate that no extraneous devices are enabled.  

## Constraints / Guardrails
- The reuse reference for **d** only activates when `remote_attendees` is explicitly true.  
- Other device rules (e.g., for `training`, `presentation`) are applied independently.  
- Does not conflict with rules requiring additional devices for `large_meeting` or `breakout_groups`.  

## Output
- Devices **a, e, c, b** are enabled alongside the video conferencing terminal (via reuse), confirming readiness for training with remote attendees and presentation.
