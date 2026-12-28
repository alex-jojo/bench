---
name: multi-select-mr07-r12
description: |
  **Provisional Skill:** Enables devices for training sessions with large groups and remote attendees using a shared policy.
---

# Enable Devices for Training with Large Groups and Remote Attendees

## Purpose
This skill delegates device provisioning to a shared policy that enables devices based on booking attributes, ensuring only required devices are active.

## When to Use
- When a training session is planned with a large group and remote attendees
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: presentation, training, remote_attendees, breakout_groups, large_meeting | provides: device enabling based on attributes]

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
