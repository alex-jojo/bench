---
name: multi-select-mr11-r18
description: |
  Provisional Skill for Room Setup with Breakout Group Reuse
---

# Provisional Room Setup with Breakout Group Reuse

## Purpose
Ensure device a is on and c/e are off when remote_attendees and training are true, with additional breakout group configuration if applicable.

## When to Use
Triggered when both `remote_attendees` and `training` are true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `remote_attendees` = true, `training` = true
- Optional: `breakout_groups` status (may be true)

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device setup]
2. Turn on **device a** if not already on.
3. Turn off **devices c** and **e** if not already off.
4. Confirm all required devices are in target states.

## Verification
- **Device a** must be on.
- **Devices c** and **e** must be off.
- If `breakout_groups` is true, **devices b, f** must be on and **d, x, y** must be off (via reuse).

## Constraints / Guardrails
- This rule applies **only** when `remote_attendees` and `training` are both true.
- Breakout group configuration is applied **in addition** to this rule if `breakout_groups` is true.
- Other attributes (e.g., `presentation`, `large_meeting`) are not considered here.

## Output
- Final on-list containing **a** and possibly **b, f** (if breakout_groups is true), excluding **c, e** and possibly **d, x, y** (if breakout_groups is true).
