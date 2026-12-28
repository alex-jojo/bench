---
name: enable-devices-based-on-attributes
description: |
  Enables devices according to the specified attributes and fixed setup policy.
---

# Enable Devices Based on Attributes

## Purpose
This skill enables room devices based on the booking attributes and venue policy, ensuring only required devices are active.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
1. Check attributes and enable devices as per policy:
   - Always required: a (main lighting)
   - Breakout_groups: f (shared whiteboard link)
   - Presentation/training: c (projector), e (lectern amplification)
   - Remote_attendees: d (video conferencing terminal)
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
