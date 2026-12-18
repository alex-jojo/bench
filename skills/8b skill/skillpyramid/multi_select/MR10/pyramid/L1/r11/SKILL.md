---
name: multi-select-mr10-r11
description: |
  Device Requirements for Meetings with Remote Attendees and Presentations
---

# Device Requirements for Meetings with Remote Attendees and Presentations

## Purpose
Configures room devices for meetings requiring remote participation and presentations, building on foundational lighting and occupancy setup.

## When to Use
- When `remote_attendees` is true and `presentation` is true
- When `training` and `breakout_groups` are false
- After confirming foundational setup with main-lighting-and-door-sign

## Inputs / Expected Context
- Room booking attributes: `remote_attendees` = true, `presentation` = true
- Precondition: main-lighting-and-door-sign must be active

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room readiness | provides: basic lighting and occupancy indication]  
2. Enable Video Conferencing Terminal (d) for remote attendees  
3. Enable Projector (c) for presentations  
4. Confirm readiness with final check  

## Verification
- Main lighting (a) and Door occupancy sign (b) are enabled via the shared skill  
- Video Conferencing Terminal (d) and Projector (c) are enabled in the on-list  
- Required for meetings with remote attendees and presentations  

## Constraints / Guardrails
- The shared skill must be enabled first as a foundational prerequisite  
- Cannot omit video conferencing terminal (d) or projector (c) for their respective conditions  
- No conditional exceptions for the shared skill's core devices  
- Must follow the fixed setup policy for device activation order

## Output
Confirmed room configuration with remote access, presentation capabilities, and foundational setup
