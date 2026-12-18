---
name: multi-select-mr01-r17
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups (with audio support)
---

# Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Breakout Groups (with audio support)

## Purpose
Configures devices for large meetings with remote attendees and breakout groups, including audio support when training is required.

## When to Use
When `large_meeting = true`, `remote_attendees = true`, and `breakout_groups = true`, with `training = false` and `presentation = false`.

## Inputs / Expected Context
- `large_meeting`, `remote_attendees`, `breakout_groups`, `training`, and `presentation` attributes set to their respective values.

## Workflow
[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
Enable device **a** ("Main lighting") for visibility in large spaces.  
Enable device **d** ("Video conferencing terminal") for remote attendees.  
Enable device **f** ("Shared whiteboard link") for collaboration during breakout groups.  
Enable device **b** ("Door occupancy sign") to indicate room availability for large groups.  

## Verification
Confirm devices **a, d, f, b** are present in the on-list. Ensure **e** ("Lectern amplification") is only enabled if `training = true`.

## Constraints / Guardrails
- Device **e** is only required when `training = true`.  
- Device **x** ("Background music") and **y** ("Decorative lights") are optional and not required by this scenario.  
- Device **c** ("Projector") is excluded unless breakout groups require visual aids, which is not confirmed here.  

## Output
Devices **a, d, f, b** enabled for large meetings with remote attendees and breakout groups. Lectern amplification enabled only if training is true.
