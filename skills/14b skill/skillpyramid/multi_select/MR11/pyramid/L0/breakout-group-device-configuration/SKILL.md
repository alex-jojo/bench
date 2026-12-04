---
name: breakout-group-device-configuration
description: |
  Configure devices for breakout groups by toggling specific switches.
---

# Breakout Group Device Configuration

## Purpose
Ensure devices a, b, and f are on while d, x, and y are off when breakout_groups is true.

## When to Use
Triggered when the booking attribute `breakout_groups` is set to true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attribute `breakout_groups` is true

## Workflow
[reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: device state configuration for breakout groups]
1. Verify the reuse reference has been applied to handle device state changes.
2. Confirm all required devices are in their target states.

## Verification
- Devices **a**, **b**, and **f** must be on.
- Devices **d**, **x**, and **y** must be off.
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This configuration applies **only** when `breakout_groups` is true.
- Other attributes (e.g., `training`, `large_meeting`) may require additional device adjustments, which are handled in separate skills.

## Output
- Final on-list containing **a**, **b**, **f** and excluding **d**, **x**, **y**.
