---
name: enable-main-lighting-and-door-occupancy-for-large-meetings
description: |
  Enable core lighting and occupancy devices for large meetings
---

# Enable Core Lighting and Occupancy for Large Meetings

## Purpose
Enable Main lighting (a) and Door occupancy sign (b) specifically when the meeting is classified as large (large_meeting=true)

## When to Use
Triggered automatically when the booking specifies `large_meeting = true` in the initial request

## Inputs / Expected Context
- Observation of `large_meeting = true` in the initial request
- No explicit override for lighting/occupancy requirements

## Workflow
[reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting and occupancy setup]

## Verification
- Devices `a` and `b` must be present in the final on-list
- Task success depends on these devices being included when `large_meeting = true`

## Constraints / Guardrails
- Only applies when `large_meeting = true`
- Does not consider other attributes (presentation, remote_attendees, etc.)
- Cannot be used as standalone solution for complex meetings with additional requirements

## Output
Devices `a` (Main lighting) and `b` (Door occupancy sign) enabled for large meetings
