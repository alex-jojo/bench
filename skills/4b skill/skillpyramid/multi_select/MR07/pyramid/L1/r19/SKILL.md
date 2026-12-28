---
name: multi-select-mr07-r19
description: |
  **Provisional Skill: Device Requirements for Training with Breakout Groups**
---

# Provisional Skill: Device Requirements for Training with Breakout Groups

## Purpose
This skill delegates device enabling to a policy-driven system that activates equipment based on booking attributes and fixed setup rules.

## When to Use
- When training sessions require breakout groups
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: attributes are defined | provides: device enabling policy]
1. Activate the device enabling policy with current attributes
2. Verify on-list contains exactly required devices
3. Ensure no unnecessary devices are enabled

## Verification
- Confirm on-list matches required devices from policy
- Validate no extra devices (e.g., d) are enabled when remote_attendees is false

## Constraints / Guardrails
- Delegates to policy-driven system for device activation
- Does not manually enable devices
- Follows fixed setup policy for always-required devices (e.g., b)

## Output
Enabled device IDs matching the booking's attributes and venue policy
