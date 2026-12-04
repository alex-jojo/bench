---
name: multi-select-mr06-r19
description: |
  Configure devices for remote training in large breakout groups
---

# Remote Training Breakout Setup

## Purpose
Execute device configuration for meetings with remote attendees, training sessions, large groups, and breakout groups using shared breakout group rules

## When to Use
When `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all true

## Inputs / Expected Context
- Booking attributes with all four conditions true
- Current device state (on-list)
- Access to breakout-group-device-configuration skill

## Workflow
1. Verify all four conditions (`remote_attendees`, `training`, `large_meeting`, `breakout_groups`) are true
2. [reuse skill: breakout-group-device-configuration | when: (training=true, large_meeting=true) | provides: device configuration for training breakout groups]
3. Confirm device state matches required configuration (a,b,e on; y off)

## Verification
Check that:
- Devices a, b, e are on
- Device y is off
- No conflicting device states exist from other rules

## Constraints / Guardrails
- Requires breakout-group-device-configuration to be available
- Only applicable when all four conditions are explicitly true
- Cannot be used independently of other setup rules

## Output
Device configuration state with a,b,e on and y off as required for remote training breakout groups
