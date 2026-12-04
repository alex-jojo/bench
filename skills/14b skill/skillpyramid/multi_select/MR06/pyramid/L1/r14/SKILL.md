---
name: multi-select-mr06-r14
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Configuration

## Purpose
Configure room devices for training sessions with breakout groups, delegating breakout-specific device toggles to a shared atomic skill.

## When to Use
When `training` is true and `breakout_groups` is true, particularly in large meetings requiring collaborative equipment.

## Inputs / Expected Context
- Current booking attributes (`training`, `breakout_groups`, `large_meeting`)
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. Confirm `training` is true and `breakout_groups` is true
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout-specific device toggles]
3. Verify that devices required by the breakout_groups policy are correctly configured (per shared skill output)
4. Ensure additional devices (c, f) are on if required by `large_meeting` or other attributes
5. Confirm no conflicting device states exist

## Verification
Confirm that:
- Breakout group devices (a, b, e) are on and y is off (validated via shared skill output)
- All devices required by the attribute combination are on
- No conflicting device states exist

## Constraints / Guardrails
- Requires breakout-group-device-configuration for breakout-specific rules
- Cannot be used independently of other setup rules
- Task failure in previous episodes indicates potential missing device states beyond breakout group configuration

## Output
A device configuration state that satisfies both breakout group requirements and additional training session requirements
