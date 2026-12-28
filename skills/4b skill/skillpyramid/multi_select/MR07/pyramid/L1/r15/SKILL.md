---
name: multi-select-mr07-r15
description: |
  Provisional Skill: Required Devices for Training with Breakout Groups (No Remote Attendees)
---

# Multi-Select MR07-R15

## Purpose
Provision required devices for training sessions with breakout groups, ensuring alignment with booking attributes and venue policy.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: attributes defined and fixed setup policy applies | provides: enabling devices based on booking attributes and venue policy]

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
