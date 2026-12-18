---
name: multi-select-mr02-r17
description: |
  Enables video conferencing, projector, and door occupancy sign for remote presentations
---

# Remote Presentation Setup

## Purpose
Provides equipment for meetings with remote attendees that include presentations.

## When to Use
- When `presentation` is true
- When `remote_attendees` is true

## Inputs / Expected Context
- Meeting type (`presentation` boolean)
- Attendance mode (`remote_attendees` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: remote_attendees = true | provides: main lighting]
2. Enable device `d` (video conferencing terminal) for remote participation
3. Enable device `c` (projector) for presentation visuals
4. Enable device `b` (door occupancy sign) to indicate room usage

## Verification
- Confirm devices `d`, `c`, and `b` are enabled in the on-list
- Verify main lighting is enabled through the reused skill

## Constraints / Guardrails
- Only applies to meetings with remote attendees and presentations
- Requires separate lighting setup for non-remote meetings
- Must be combined with other skills for complete device configurations

## Output
- Video conferencing terminal (`d`), projector (`c`), and door occupancy sign (`b`) enabled
- Main lighting enabled via shared skill for visibility
