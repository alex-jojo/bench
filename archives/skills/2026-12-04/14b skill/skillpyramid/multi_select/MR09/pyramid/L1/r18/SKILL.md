---
name: multi-select-mr09-r18
description: |
  Provisional Skill with breakout groups configuration reuse
---

# Multi-Select MR09-R18 with Breakout Groups Delegation

## Purpose
Apply device configuration rules for training sessions with remote attendees, with a delegate for breakout group setup.

## When to Use
Triggered when `training=true` and `remote_attendees=true` in the booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes, specifically `training` and `remote_attendees`

## Workflow
1. Check if `training=true` and `remote_attendees=true` in the booking.
2. If breakout_groups is true, [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device configuration] to configure devices a, b, d, and x.
3. If breakout_groups is false, proceed with local configuration:
   - Set devices a and b to **on**
   - Set device e to **off**
4. Verify that all required devices are on and others are off.

## Verification
Confirm that devices a and b are on, and device e is off when `training=true` and `remote_attendees=true`. Use `ready()` to finalize the configuration once all adjustments are made.

## Constraints / Guardrails
- This skill only applies when `training=true` and `remote_attendees=true`.
- Breakout group configuration is delegated to the shared skill when applicable.
- Does not account for interactions with `large_meeting` or other attributes (handled by other skills).

## Output
Devices a and b are on, device e is off, with the room marked as ready when all adjustments are complete.
