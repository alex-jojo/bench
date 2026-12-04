---
name: multi-select-mr09-r10
description: |
  Provisional Skill for Booking R10 with breakout-groups reuse
---

# Provisional Skill for Booking R10

## Purpose
Configure devices for meetings with presentation, remote attendees, large group, and breakout groups by combining breakout group setup with additional device requirements.

## When to Use
Triggered when `presentation`, `remote_attendees`, `large_meeting`, and `breakout_groups` are all true in booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`

## Workflow
1. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device setup]
2. After applying breakout group configuration, ensure:
   - Devices **c**, **e**, and **f** are turned on
   - Device **x** remains off (already handled by breakout-groups-configuration)
   - Verify no other devices are on (specifically, device **d** must be off)

## Verification
- Confirm devices **a**, **b**, **c**, **e**, **f** are on
- Confirm devices **d**, **x** are off
- Use `ready()` after all adjustments

## Constraints / Guardrails
- Requires breakout_groups=true to trigger
- Assumes other attributes (presentation, remote_attendees, large_meeting) are true
- Must explicitly verify device **d** is off (not handled by breakout-groups-configuration)

## Output
Devices **a, b, c, e, f** on; **d, x** off with room marked ready
