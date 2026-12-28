---
name: multi-select-mr07-r02
description: |
  Provisional Skill: Enables devices based on attributes and fixed policy, delegating to canonical skill
---

# Multi-Select MR07 R02

## Purpose
Enables room devices according to booking attributes and venue policy, delegating to the canonical "enable-devices-based-on-attributes" skill for core logic.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: attributes defined | provides: device enabling logic]
1. Delegate device enabling to canonical skill for attribute-driven logic
2. Apply fixed setup policy for untested devices (e.g., b)

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
