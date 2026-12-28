---
name: multi-select-mr07-r20
description: |
  Enables devices based on booking attributes using a reusable policy
---

# Multi-Select MR07 R20

## Purpose
Enables room devices according to booking attributes using a reusable policy for device activation

## When to Use
- When booking attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
1. Check booking attributes
2. [reuse skill: enable-devices-based-on-attributes | when: attributes defined | provides: enabled devices]
3. Verify on-list contains exactly the required devices
4. Ensure no unnecessary devices are enabled

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled
- Validate device IDs match the output of the reusable skill

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested
- Reuse the canonical skill for consistent device activation

## Output
Enabled device IDs matching the booking's attributes and venue policy
