---
name: multi-select-mr11-r14
description: |
  Provisional Skill for Room Setup with Breakout Group Reuse
---

# Provisional Room Setup with Breakout Group Handling

## Purpose
Handle room setup for bookings with `presentation`, `remote_attendees`, `training`, and `large_meeting` all true, while delegating breakout group device configuration to a shared skill.

## When to Use
Triggered when `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true. Also applies if `breakout_groups` is true in this context.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting` all true
- Optional: `breakout_groups` may be true (requires separate check)

## Workflow
1. Turn on devices **c** and **e** if not already on.
2. Turn off device **y** if not already off.
3. If `breakout_groups` is true, [reuse skill: breakout-group-device-configuration | when: breakout_groups true | provides: configure breakout group devices].
4. Confirm all required devices are in their target states.

## Verification
- Devices **c** and **e** must be on.
- Device **y** must be off.
- If `breakout_groups` is true, devices **a**, **b**, **f** must be on, and **d**, **x**, **y** must be off.
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This rule applies **only** when `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true.
- The breakout group configuration is delegated to `breakout-group-device-configuration` if `breakout_groups` is true.
- Other attributes (e.g., `training`, `large_meeting`) may require additional device adjustments, which are handled in separate skills.

## Output
- Final on-list containing **c**, **e** (and possibly **a**, **b**, **f** if `breakout_groups` is true) and excluding **y** (and possibly **d**, **x**, **y** if `breakout_groups` is true).
