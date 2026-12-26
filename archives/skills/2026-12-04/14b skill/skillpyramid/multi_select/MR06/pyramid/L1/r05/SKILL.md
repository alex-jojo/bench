---
name: multi-select-mr06-r05
description: |
  Room setup rule for breakout group device configuration with remote attendees
---

# Room Setup for Breakout Groups (R05)

## Purpose
Configure devices for breakout groups when both presentation and remote_attendees attributes are true.

## When to Use
When `breakout_groups` is true and `presentation` and `remote_attendees` are both true.

## Inputs / Expected Context
- Current booking attributes (especially `breakout_groups`, `presentation`, `remote_attendees`)
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. Check if `breakout_groups` is true
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: device configuration based on attribute combinations]
3. Verify final device state matches required configuration

## Verification
Confirm that:
- Devices **d** and **f** are on
- Device **c** is off
- All other devices remain in their initial state unless modified by other rules

## Constraints / Guardrails
- This rule applies only when `presentation` and `remote_attendees` are both true
- Cannot be used independently of other setup rules

## Output
Device configuration state with **d**, **f** on and **c** off, as required for breakout groups with remote attendees
