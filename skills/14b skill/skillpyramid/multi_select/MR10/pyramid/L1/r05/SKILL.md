---
name: multi-select-mr10-r05
description: |
  Provisional Skill with breakout group delegation
---

# Large Meeting Breakout Configuration

## Purpose
Enable devices `d` and `f` while disabling device `c` for large meetings with breakout groups, delegating core breakout group device activation to a shared skill.

## When to Use
- When `large_meeting: true` and `breakout_groups: true` in the booking attributes.

## Inputs / Expected Context
- Observation of `large_meeting: true` and `breakout_groups: true` in the current booking.
- Access to the shared skill `breakout-groups-activate-a-b` for breakout group device activation.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: activate devices a and b]
2. Turn on device `d` if it is not already on.
3. Turn on device `f` if it is not already on.
4. Turn off device `c` if it is not already off.

## Verification
- Confirm that devices `a`, `b`, `d`, and `f` are in the `on` state in the final `on-list`.
- Confirm that device `c` is in the `off` state in the final `on-list`.

## Constraints / Guardrails
- This rule applies **only** when `large_meeting: true` and `breakout_groups: true`. 
- Delegates breakout group device activation to `breakout-groups-activate-a-b` which handles `a` and `b` independently of other attributes.
- Does not address other devices (e.g., `x`, `y`) which may have independent requirements.

## Output
- Devices `a`, `b`, `d`, and `f` are on, and device `c` is off, satisfying both breakout group and large meeting configuration requirements.
