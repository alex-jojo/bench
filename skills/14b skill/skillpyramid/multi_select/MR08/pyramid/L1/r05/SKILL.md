---
name: multi-select-mr08-r05
description: |
  Room Setup for Breakout Groups and Large Meetings with Reused Device F Control
---

# Room Setup for Breakout Groups and Large Meetings

## Purpose
Configure room devices for breakout groups and large meetings while reusing a shared capability for device `f`.

## When to Use
When the booking attributes include `breakout_groups=true` and/or `large_meeting=true`.

## Inputs / Expected Context
- Observation of `breakout_groups: true` and/or `large_meeting: true` in the booking attributes.
- Devices `a` and `b` may be always required (no attribute-specific rules).

## Workflow
1. Check if `breakout_groups` is true:
   - If true, [reuse skill: breakout-groups-device-f-on | when: breakout_groups=true | provides: device f on]
2. Check if `breakout_groups` is true and `large_meeting` is true:
   - If true, ensure devices `d` and `e` are turned on.
3. If `presentation` is false, ensure device `c` is turned off.
4. Confirm the final on-list includes required devices and matches the booking attributes.

## Verification
- Device `f` must be present in the final on-list when `breakout_groups` is true (via reused skill).
- Devices `d` and `e` must be on when both `breakout_groups` and `large_meeting` are true.
- Device `c` must be off when `presentation` is false.
- Task success depends on all conditions being met.

## Constraints / Guardrails
- The reuse reference for `f` applies **only** when `breakout_groups` is true.
- This rule does not override other device rules for `d`, `e`, or `c`.
- No effect if `breakout_groups` is false or `large_meeting` is false (unless both are true for `d` and `e`).

## Output
- Device `f` is on when `breakout_groups` is true (via reused skill).
- Devices `d` and `e` are on when both `breakout_groups` and `large_meeting` are true.
- Device `c` is off when `presentation` is false.
