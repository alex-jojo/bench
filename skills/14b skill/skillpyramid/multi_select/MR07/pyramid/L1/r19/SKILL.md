---
name: multi-select-mr07-r19
description: |
  Provisional Skill for Instance R19 with lighting delegation
---

# Provisional Skill for Instance R19

## Purpose
Configure required devices for training sessions with large groups and in-person attendance, delegating baseline lighting activation to a shared atomic capability

## When to Use
For training sessions where `large_meeting` = true, `remote_attendees` = false, and `presentation` = false

## Inputs / Expected Context
- Meeting type: Training session
- Attributes: `large_meeting` = true, `remote_attendees` = false, `presentation` = false
- Device catalog: a, b, c, d, e, f, x, y

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]
2. Enable device "f" (Shared whiteboard link) using enable_device("f")
3. Enable device "e" (Lectern amplification) using enable_device("e")
4. Enable device "b" (Door occupancy sign) using enable_device("b")

## Verification
- The on-list must contain "a" (Main lighting), "f", "e", and "b" after execution
- Device status shows all required devices as enabled
- No unintended devices (c, d, x, y) should be present in the on-list

## Constraints / Guardrails
- Only applicable for training sessions with specific attribute values
- Cannot override the shared lighting activation workflow
- Must avoid enabling projector (c) or video conferencing terminal (d) under these conditions

## Output
Required devices for training sessions with large groups and in-person attendance are enabled and ready for use
