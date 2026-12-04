---
name: multi-select-mr06-r09
description: |
  Room Setup with Breakout Group Delegation
---

# Room Setup with Breakout Group Delegation

## Purpose
Configure room devices based on meeting attributes, delegating breakout group setup to a specialized skill.

## When to Use
When handling bookings with `presentation: true`, `large_meeting: true`, and `breakout_groups: false` or `true`.

## Inputs / Expected Context
- Current booking attributes (`presentation`, `large_meeting`, `breakout_groups`)
- Initial device state (on-list)
- Policy rules for device configuration

## Workflow
1. Check if `breakout_groups` is true  
   [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device configuration]  
2. If `breakout_groups` is false:  
   a. Confirm `presentation` is true and `large_meeting` is true  
   b. Ensure devices **a** and **c** are on  
   c. Ensure devices **d** and **x** are off  

## Verification
Confirm that:  
- When `breakout_groups` is true, all breakout group configuration rules are applied via the delegated skill  
- When `breakout_groups` is false, devices **a** and **c** are on and **d**/**x** are off  
- No conflicting device states exist  

## Constraints / Guardrails
- Requires `breakout-group-device-configuration` skill for breakout group handling  
- Only applies to bookings with `presentation: true` and `large_meeting: true`  
- Cannot be used independently of other setup rules  

## Output
A device configuration state that satisfies both breakout group requirements (when applicable) and the baseline rules for large meetings with presentations
