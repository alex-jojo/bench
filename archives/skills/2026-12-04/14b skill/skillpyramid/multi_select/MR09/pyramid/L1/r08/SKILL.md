---
name: multi-select-mr09-r08
description: |
  Provisional Skill with breakout groups configuration reuse
---

# Multi-Select Configuration for Training and Remote Attendance

## Purpose
Configure devices based on training and remote_attendees attributes, reusing breakout groups configuration for shared device adjustments

## When to Use
Triggered when `training` is true and `remote_attendees` is true

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `training`, `remote_attendees`, `large_meeting`, `breakout_groups`

## Workflow
1. Check if `training` is true and `remote_attendees` is true
2. If breakout_groups is true, [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device configuration]
3. If breakout_groups is false:
   - Set devices a and b to **on**
   - If `large_meeting` is true, set device f to **off**
4. Verify that all required devices are on and others are off

## Verification
Confirm that:
- Devices a and b are on (or configured via breakout-groups-configuration)
- Device f is off if `large_meeting` is true
- Use `ready()` to finalize configuration

## Constraints / Guardrails
- Only applies when `training` and `remote_attendees` are both true
- Breakout groups configuration is reused when applicable
- Does not account for interactions with other attributes beyond `large_meeting`

## Output
Devices a and b are on (or configured via breakout-groups-configuration), device f is off if `large_meeting` is true, with room marked as ready when all adjustments are complete.
