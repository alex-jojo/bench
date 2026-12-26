---
name: multi-select-mr09-r17
description: |
  Provisional Skill for Instance R17 with video conferencing delegation
---

# Provisional Skill for Instance R17

## Purpose
Provision devices for meetings based on attributes like presentation, large_meeting, and breakout_groups, with explicit delegation for remote attendees.

## When to Use
Triggered when `presentation`, `large_meeting`, or `breakout_groups` are true, and optionally when `remote_attendees` is true.

## Inputs / Expected Context
- Observations of `presentation`, `large_meeting`, `breakout_groups`, and `remote_attendees` attributes
- Historical evidence linking attributes to devices (e.g., `a` for `breakout_groups`)

## Workflow
1. Enable device `c` (Projector) if `presentation` is true.
2. Enable device `b` (Door occupancy sign) if `large_meeting` is true.
3. Enable device `a` (Main lighting) if `breakout_groups` is true.
4. If `remote_attendees` is true:  
   [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: enable device d]

## Verification
- Confirm `a`, `b`, and `c` are enabled when their respective attributes are true.
- Confirm device `d` is enabled if `remote_attendees` is true (via reuse reference).

## Constraints / Guardrails
- Only applies to meetings with `presentation`, `large_meeting`, or `breakout_groups` true.
- Device `d` is only enabled via reuse when `remote_attendees` is explicitly true.
- Does not assume device `d` is needed for other attributes.

## Output
Devices `a`, `b`, and `c` enabled based on meeting attributes, with optional device `d` enabled for remote attendees.
