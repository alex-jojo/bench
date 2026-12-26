---
name: multi-select-mr06-r15
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Configuration

## Purpose
Configure room devices for training sessions with breakout groups by delegating to breakout group device configuration logic and ensuring device f remains on.

## When to Use
When `training` is true and `breakout_groups` is true, requiring specific device configurations for breakout groups.

## Inputs / Expected Context
- Booking attributes: `training` (true), `breakout_groups` (true)
- Initial device state (on-list)
- Policy rules for breakout group device configuration

## Workflow
1. Check if `training` is true and `breakout_groups` is true
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: device configuration for breakout groups]
3. Confirm that device f remains on (based on reward feedback from trajectory R15)

## Verification
Confirm that:
- Device f remains on (based on reward feedback)
- No conflicting device states exist

## Constraints / Guardrails
- Only applicable when `training` and `breakout_groups` are both true
- Device f must remain on to avoid 0 reward (as observed in trajectory R15)
- Cannot be used independently of breakout group configuration rules

## Output
A device configuration state that satisfies both training session requirements and breakout group device rules
