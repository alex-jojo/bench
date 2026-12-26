---
name: breakout-group-device-configuration
description: |
  Configure devices based on breakout_groups attribute and attribute combinations
---

# Breakout Group Device Configuration

## Purpose
Toggle specific devices on/off when breakout_groups is true, with device selections dependent on other booking attributes.

## When to Use
When `breakout_groups` is true, regardless of other attributes (presentation, remote_attendees, training, large_meeting).

## Inputs / Expected Context
- Current booking attributes (especially `breakout_groups`)
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
[reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: device configuration for breakout groups]
1. Check if `breakout_groups` is true
2. Identify attribute combinations (e.g., training, large_meeting, remote_attendees)
3. Apply device configuration rules specific to the attribute combination:
   - For (training=true, large_meeting=true): turn on a, b, e; turn off y
   - For (presentation=true, remote_attendees=true): turn on d, f; turn off c
   - For (presentation=true, large_meeting=true): turn on a, c; turn off d, x
   - For (training=true, breakout_groups=true): turn on a, b, e; turn off y
   - For (presentation=true, training=true, breakout_groups=true): turn on a, b, c, e, f; turn off d, y
   - For (remote_attendees=true, large_meeting=true): turn on a, c, e; turn off f, x
   - For (remote_attendees=true, training=true, breakout_groups=true): turn on a, b, c, e, f; turn off d, y

## Verification
Confirm that:
- All devices required by the attribute combination are on
- All devices prohibited by the attribute combination are off
- No conflicting device states exist

## Constraints / Guardrails
- This skill is a subset of full room setup policies
- Device configurations depend on combinations of up to two attributes
- Cannot be used independently of other setup rules

## Output
A device configuration state that satisfies the breakout group requirements for the current attribute combination
