---
name: multi-select-mr09-r13
description: |
  Provisional Skill for Room Setup (Instance R13) with breakout groups delegation
---

# Provisional Skill for Room Setup (Instance R13)

## Purpose
Apply room configuration rules for specific attribute combinations, including breakout groups configuration via reuse.

## When to Use
Triggered when `presentation`, `training`, and `breakout_groups` are all true, and `remote_attendees` and `large_meeting` are false.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `presentation`, `training`, `breakout_groups`, `remote_attendees`, `large_meeting`

## Workflow
1. Check if `presentation`, `training`, and `breakout_groups` are all true, and `remote_attendees` and `large_meeting` are false.
2. If true:
   [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device configuration]
   3. Set device `c` to **on** (not handled by the reused skill)
   4. Set device `y` to **off** (not handled by the reused skill)
3. Verify all required devices are on and others are off.

## Verification
Confirm devices `a`, `b`, `c` are on; `d`, `x`, `y` are off. Use `ready()` to finalize configuration.

## Constraints / Guardrails
- This rule only applies to the specific attribute combination described.
- Breakout group configuration is delegated to the shared skill `breakout-groups-configuration`.
- Device `c` and `y` state adjustments are specific to this rule's conditions.

## Output
Devices `a`, `b`, `c` on; `d`, `x`, `y` off with room marked ready.
