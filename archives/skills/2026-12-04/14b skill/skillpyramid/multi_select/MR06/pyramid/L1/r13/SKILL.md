---
name: multi-select-mr06-r13
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Skill for Room Setup

## Purpose
Configure room devices for a specific booking scenario involving presentations, training, and breakout groups by delegating breakout group device configuration to a shared atomic skill.

## When to Use
When the booking includes **presentation: true**, **training: true**, and **breakout_groups: true**, with **remote_attendees: false** and **large_meeting: false**.

## Inputs / Expected Context
- Current booking attributes (presentation, training, breakout_groups, remote_attendees, large_meeting)
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. Confirm booking attributes match: presentation=true, training=true, breakout_groups=true, remote_attendees=false, large_meeting=false
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device configuration]
3. Verify final device state matches required on-list `["a","b","c","e","f"]` and off-list `["d","y"]`

## Verification
Confirm that:
- The breakout-group-device-configuration skill executed successfully
- Devices a, b, c, e, f are on
- Devices d and y are off
- No conflicting device states exist

## Constraints / Guardrails
- This skill is a subset of full room setup policies
- Requires breakout_groups=true to trigger delegation
- Cannot be used independently of other setup rules
- Device configurations depend on combinations of up to two attributes

## Output
A device configuration state that satisfies the breakout group requirements for the current attribute combination, with specific on/off states for devices a-f and y
