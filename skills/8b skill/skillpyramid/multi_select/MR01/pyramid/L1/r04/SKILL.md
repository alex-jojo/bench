---
name: multi-select-mr01-r04
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees
---

# Provisional Skill: Device Requirements for Large Meetings with Remote Attendees

## Purpose
Configures essential devices for large meetings with remote attendees, including foundational lighting.

## When to Use
When `large_meeting` is true, `remote_attendees` is true, `training` is false, `presentation` is false, and `breakout_groups` is false.

## Inputs / Expected Context
No specific inputs; activation is mandatory for large meetings with remote participants.

## Workflow
1. [reuse skill: main-lighting | when: lighting activation | provides: basic illumination]  
2. Enable video conferencing terminal (d) for remote attendees.  
3. Enable door occupancy sign (b) for large group visibility.  
4. Enable lectern amplification (e) for audibility in large spaces.  

## Verification
Confirm 'a' is present in the on-list before proceeding with other devices. Validate that devices d, b, and e are enabled as required.

## Constraints / Guardrails
Mandatory inclusion of main-lighting via reuse. Cannot omit foundational lighting. Other devices depend on specific attributes.  

## Output
Configured devices for large meetings with remote attendees, including mandatory lighting.
