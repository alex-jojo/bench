---
name: multi-select-mr01-r16
description: |
  Device Selection for Training with Remote Attendees and Large Groups (includes foundational lighting)
---

# Device Selection for Training with Remote Attendees and Large Groups

## Purpose
Selects essential devices for training sessions with remote attendees and large groups, including foundational lighting.

## When to Use
When `training = true`, `remote_attendees = true`, `large_meeting = true`, `presentation = false`, and `breakout_groups = false`.

## Inputs / Expected Context
- `training` flag indicating a training session
- `remote_attendees` flag for remote participation
- `large_meeting` flag for group size
- `presentation` flag for presentation needs
- `breakout_groups` flag for group splitting

## Workflow
[reuse skill: main-lighting | when: any meeting | provides: basic lighting]  
Enable device 'd' (Video conferencing terminal) for remote attendees.  
Enable device 'e' (Lectern amplification) for training sessions.

## Verification
Confirm 'a' (Main lighting), 'd' (Video conferencing terminal), and 'e' (Lectern amplification) are present in the on-list.

## Constraints / Guardrails
- `a` (Main lighting) is mandatory and cannot be omitted.  
- `b` (Door occupancy sign) is explicitly excluded due to lack of attribute linkage.  
- `c` (Projector) and `f` (Shared whiteboard link) are excluded due to `presentation = false` and `breakout_groups = false`.

## Output
Configured devices: 'a' (Main lighting), 'd' (Video conferencing terminal), and 'e' (Lectern amplification) for training with remote attendees and large groups.
