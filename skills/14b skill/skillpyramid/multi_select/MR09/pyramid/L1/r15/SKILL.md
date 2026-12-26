---
name: multi-select-mr09-r15
description: |
  Multi-Select Configuration with Reuse for Remote Attendees
---

# Multi-Select Room Configuration for Training Sessions

## Purpose
Configure room devices for training sessions with large groups, including delegation to shared video conferencing capability when remote attendees are present

## When to Use
For training sessions with:
- `training=true`
- `large_meeting=true`
- `breakout_groups=true`
- `remote_attendees` (either true or false)

## Inputs / Expected Context
- Booking attributes: training, large_meeting, breakout_groups, remote_attendees
- Device catalog with IDs a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal)
- Access to shared skill: enable-video-conferencing-when-remote

## Workflow
1. Check if `training=true` and `large_meeting=true`  
2. Enable Main lighting (a) for training sessions  
3. Enable Door occupancy sign (b) for large meetings  
4. If `remote_attendees=true`, [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees=true | provides: enable device d]  
5. Verify final on-list contains exactly a, b, and d (or d if remote_attendees=false)

## Verification
- Confirm device a is enabled for all training sessions  
- Confirm device b is enabled for all large meetings  
- Confirm device d is enabled only when remote_attendees=true  
- Ensure task success with exact match of required devices

## Constraints / Guardrails
- Only applies to training sessions with breakout groups  
- Does not require Shared whiteboard link (f) or Decorative lights (y)  
- Must not include extraneous devices like Projector (c) or Lectern amplification (e)  
- Requires explicit verification of final on-list completeness

## Output
Room configuration with:  
- Main lighting (a) enabled for training  
- Door occupancy sign (b) enabled for large meetings  
- Video conferencing terminal (d) enabled conditionally based on remote_attendees status
