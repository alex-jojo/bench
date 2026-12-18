---
name: multi-select-mr01-r02
description: |
  Skill with reuse of main-lighting for foundational lighting
---

# Multi-Select MR01-R02

## Purpose
Enables required devices for large in-person presentations, including reusable main lighting.

## When to Use
When `large_meeting = true`, `presentation = true`, and `remote_attendees = false`.

## Inputs / Expected Context
- `large_meeting` (boolean)
- `presentation` (boolean)
- `remote_attendees` (boolean)

## Workflow
[reuse skill: main-lighting | when: lighting activation | provides: basic illumination]
Enable device 'b' (Door occupancy sign), 'c' (Projector), and 'e' (Lectern amplification) in that order. Call `ready()` to confirm setup.

## Verification
Confirm 'b', 'c', and 'e' are present in the on-list. Ensure 'a' (Main lighting) is implicitly enabled via the reused skill.

## Constraints / Guardrails
- Cannot omit 'b' (Door occupancy sign) per observed setup
- Excludes 'd' (Video conferencing terminal) and 'f' (Shared whiteboard link) due to `remote_attendees = false`

## Output
Complete device configuration for large in-person presentations with foundational lighting
