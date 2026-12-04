---
name: multi-select-mr06-r01
description: |
  Configure breakout group devices using shared configuration logic
---

# Breakout Group Setup (Delegated)

## Purpose
Delegate breakout group device configuration to a shared atomic skill based on `breakout_groups` attribute

## When to Use
When `breakout_groups` is true and all other attributes (presentation, remote_attendees, training, large_meeting) are false

## Inputs / Expected Context
- Current booking attributes with `breakout_groups` = true
- Initial device state (on-list)
- Policy rules for breakout group device configuration

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: device configuration]
2. Confirm that the shared skill has applied the required configuration:
   - Device **f** must be **on**
   - Devices **d** and **x** must be **off**
   - Devices **a** and **b** remain **on** (baseline state)

## Verification
Verify that:
- Device **f** is on
- Devices **d** and **x** are off
- Devices **a** and **b** remain on
- No conflicting device states exist

## Constraints / Guardrails
- This skill relies entirely on the breakout-group-device-configuration shared skill
- Only applicable when `breakout_groups` is true and other attributes are false
- Cannot be used independently of the shared configuration logic

## Output
A device configuration state where:
- f: on
- d, x: off
- a, b: on (from baseline)
