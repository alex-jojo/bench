---
name: breakout-groups-configuration
description: |
  Configure devices a, b, d, and x based on breakout-groups attribute
---

# Breakout Groups Configuration

## Purpose
Adjust devices a, b, d, and x to their required states when breakout_groups is true, following the room setup policy.

## When to Use
Triggered when `breakout_groups` is true in the booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes, specifically `breakout_groups`

## Workflow
1. Check if `breakout_groups` is true in the booking.
2. If true, apply the following configuration:
   - [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: device state configuration]
   - Set devices a and b to **on**
   - Set devices d and x to **off**
3. Verify that all required devices are on and others are off.

## Verification
Confirm that devices a and b are on, and devices d and x are off when `breakout_groups` is true. Use `ready()` to finalize the configuration once all adjustments are made.

## Constraints / Guardrails
- This skill only applies when `breakout_groups` is explicitly true.
- Does not account for interactions with other attributes like `training`, `remote_attendees`, or `large_meeting` (handled by other skills).

## Output
Devices a and b are on, devices d and x are off, with the room marked as ready when all adjustments are complete.
