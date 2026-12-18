---
name: multi-select-mr10-r01
description: |
  Enables video conferencing terminal (d) for remote attendees when large_meeting and remote_attendees are true, reusing core lighting and occupancy setup
---

# Large Meeting with Remote Attendees

## Purpose
Handles remote meeting setup by reusing essential room readiness components and adding video conferencing capabilities

## When to Use
- When `large_meeting` is true and `remote_attendees` is true
- For meetings requiring video conferencing with large in-person groups

## Inputs / Expected Context
- Room booking request with `large_meeting` = true
- `remote_attendees` = true
- No presentation or breakout groups

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: large_meeting and remote_attendees | provides: basic room setup]
2. Enable video conferencing terminal (d) for remote participants
3. Confirm readiness with final check

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled through reused skill
- Video conferencing terminal (d) is active
- No conflicting devices are present

## Constraints / Guardrails
- Requires core lighting/occupancy setup from main-lighting-and-door-sign
- Must enable video conferencing terminal for remote attendees
- Cannot be used for non-large meetings or without remote participants

## Output
Confirmed large meeting setup with video conferencing and basic room readiness
