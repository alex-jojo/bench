---
name: breakout-groups-enable-f
description: |
  Enable device f when breakout_groups is true
---

# Breakout Group Device Enablement

## Purpose
Ensure device f is in the on-state whenever breakout_groups attribute is true, as required by multiple room setup policies.

## When to Use
- When breakout_groups is explicitly true in booking attributes
- When device f needs to be activated as part of a breakout group configuration

## Inputs / Expected Context
- Booking attributes object containing breakout_groups flag
- Current device state (on-list) to verify device f status

## Workflow
1. Check if breakout_groups is true in booking attributes
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: enable device f]
3. Confirm device f is in on-list after operation

## Verification
- Device f must be in the on-list when breakout_groups is true
- No verification required when breakout_groups is false

## Constraints / Guardrails
- Only applies when breakout_groups is true
- Does not handle other device configuration requirements
- Should be reused in skills requiring breakout group device activation

## Output
Device f is enabled (on) when breakout_groups is true, as required by multiple room setup policies.
