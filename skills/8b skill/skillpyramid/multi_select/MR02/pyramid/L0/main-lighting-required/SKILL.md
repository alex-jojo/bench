---
name: main-lighting-required
description: |
  Ensures main lighting is enabled for visibility in meetings with large groups, training sessions, or remote attendees
---

# Main Lighting Requirement

## Purpose
Provides consistent visibility by enabling main lighting in scenarios requiring visibility for large groups, training, or remote participation.

## When to Use
- When `large_meeting` is true
- When `training` is true
- When `remote_attendees` is true

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting or training or remote_attendees | provides: Main lighting activation for visibility]
2. Enable device `a` (Main lighting) as it is always required for visibility in these contexts
3. No additional devices are needed for this capability

## Verification
- Confirm device `a` is enabled in the on-list
- No reward is given for enabling other devices

## Constraints / Guardrails
- Only applies to the specified meeting contexts
- Does not handle lighting requirements for small meetings or non-training sessions
- Must be combined with other skills for complete device setups

## Output
- Device `a` (Main lighting) enabled for visibility in large meetings, training sessions, or remote attendee scenarios
