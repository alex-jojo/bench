---
name: multi-select-mr06-r02
description: |
  Provisional Skill with Breakout Group Delegation
---

# Provisional Skill with Breakout Group Delegation

## Purpose
Apply breakout group device configuration when `breakout_groups` is true, while addressing unresolved dependencies from trajectory R02.

## When to Use
When `breakout_groups` is true and the room setup includes presentation, large meetings, or other attributes requiring device adjustments.

## Inputs / Expected Context
- Booking attributes including `breakout_groups`, `presentation`, `large_meeting`, `training`, `remote_attendees`
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device configuration]
2. Verify that devices `a`, `d`, and `x` are off (as observed in R02) and `c`, `f` are on
3. Confirm device `b` remains on (untested in original trajectory)
4. Check if additional devices (`a`, `d`, `x`) need to be reactivated based on `presentation: true` requirements

## Verification
Confirm that:
- Breakout group configuration is applied via reuse reference
- Devices `a`, `d`, `x` are off (as in R02)
- Devices `c`, `f` are on (as in R02)
- Device `b` remains on (untested but preserved from original state)

## Constraints / Guardrails
- Depends on breakout-group-device-configuration for core logic
- Preserves original R02 observations about device states
- Acknowledges unresolved dependency on `presentation` requirements
- Cannot be used independently of full room setup policy

## Output
Device configuration state that satisfies breakout group requirements and preserves R02 observations about `a`, `d`, `x`, `c`, `f`, and `b` states
