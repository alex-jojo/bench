---
name: multi-select-mr06-r04
description: |
  Configure devices for training with breakout groups using shared logic
---

# Device Configuration for Training with Breakouts

## Purpose
Delegate breakout group device configuration to shared logic when training, large_meeting, and breakout_groups are all true

## When to Use
When `training=true`, `large_meeting=true`, and `breakout_groups=true`

## Inputs / Expected Context
- Current booking attributes (training, large_meeting, breakout_groups)
- Initial device state (on-list)

## Workflow
1. Check if `training=true`, `large_meeting=true`, and `breakout_groups=true`
2. [reuse skill: breakout-group-device-configuration | provides: device configuration for breakout groups in training scenarios]

## Verification
Confirm that:
- The shared breakout group configuration skill has been applied
- Devices a, b, e are on and y is off (as validated in R04)
- No conflicting device states exist

## Constraints / Guardrails
- Requires breakout-group-device-configuration to be available
- Only applicable when all three attributes (training, large_meeting, breakout_groups) are true
- Cannot be used independently of other setup rules

## Output
Device configuration state validated by breakout-group-device-configuration for training scenarios with breakout groups
