---
name: multi-select-mr09-r15
description: |
  Configure breakout groups with training-specific adjustments
---

# Breakout Groups with Training Configuration

## Purpose
Adjust devices for breakout groups when training is active, combining shared configuration with training-specific rules.

## When to Use
Triggered when `breakout_groups` is true and `training` is true in the booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `breakout_groups`, `training`

## Workflow
1. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: base breakout group device setup]
2. If `training` is true, explicitly set device `f` to **off** (this ensures compliance with training-specific rules not covered by the shared configuration)
3. Verify that:
   - Devices `a` and `b` are on (from shared configuration)
   - Devices `d` and `x` are off (from shared configuration)
   - Device `f` is off (training-specific rule)
4. Call `ready()` when all conditions are met

## Verification
- Confirm devices `a`, `b` are on
- Confirm devices `d`, `x`, `f` are off
- Use `ready()` to finalize configuration

## Constraints / Guardrails
- Only applies when both `breakout_groups` and `training` are true
- Requires explicit verification of device `f` state beyond shared configuration
- Does not handle interactions with other attributes like `remote_attendees`

## Output
Devices `a` and `b` are on, devices `d`, `x`, and `f` are off with room marked as ready
