---
name: multi-select-mr06-r11
description: |
  Delegate breakout group device configuration to shared skill when large_meeting and breakout_groups are true
---

# Large Meeting Breakout Group Setup

## Purpose
Delegate breakout group device configuration to shared skill when large_meeting and breakout_groups attributes are both true

## When to Use
When `large_meeting: true` and `breakout_groups: true` in booking attributes

## Inputs / Expected Context
- Booking attributes with `large_meeting: true` and `breakout_groups: true`
- Current device state (on-list)
- Policy rules for breakout group device configuration

## Workflow
1. Verify `large_meeting` and `breakout_groups` are both true
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true and large_meeting=true | provides: attribute-based device configuration]
3. Confirm resulting device state meets breakout group requirements for large meetings

## Verification
Ensure:
- The shared skill's output satisfies all device configuration rules for the attribute combination
- No conflicting device states exist in the final on-list

## Constraints / Guardrails
- Requires breakout-group-device-configuration to handle attribute-specific device rules
- Cannot be used independently of breakout group policy
- Only applicable when both large_meeting and breakout_groups are true

## Output
Device configuration state satisfying breakout group requirements for large meeting scenarios
