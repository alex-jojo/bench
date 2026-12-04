---
name: multi-select-mr09-r01
description: |
  Provisional Breakout Groups Configuration with Reuse
---

# Provisional Breakout Groups Configuration with Reuse

## Purpose
Delegate breakout groups device configuration to a shared skill, with applicability constraints.

## When to Use
Triggered when `breakout_groups` is true and all other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) are false.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes, specifically `breakout_groups` and other attributes

## Workflow
1. Verify that `breakout_groups` is true and all other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) are false.
2. [reuse skill: breakout-groups-configuration | when: breakout_groups=true and other attributes false | provides: device state adjustments for breakout groups]
3. Confirm the room is ready using `ready()` after delegation.

## Verification
Ensure devices a and b are on, and d and x are off when `breakout_groups` is true and other attributes are false. Verify via `ready()`.

## Constraints / Guardrails
- Only applies when `breakout_groups` is true and other attributes are explicitly false.
- Does not handle interactions with other attributes (see breakout-groups-configuration for general rules).

## Output
Devices a and b are on, devices d and x are off, with room marked ready if conditions are met.
