---
name: multi-select-mr11-r02
description: |
  Configure devices for training, presentations, and large meetings while delegating breakout group setup.
---

# Multi-Select Configuration for R02

## Purpose
Handle device configuration for `training`, `presentation`, `remote_attendees`, and `large_meeting` attributes, delegating breakout group setup to a shared skill.

## When to Use
Triggered when the booking attribute `training`, `presentation`, `remote_attendees`, or `large_meeting` is true, or when `breakout_groups` is true (delegated).

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `training`, `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device setup]
2. If `training` is true, turn on device **c** if not already on.
3. If `presentation` is true, turn on device **e** if not already on.
4. If `remote_attendees` is false, turn off device **x** if not already off.
5. If `breakout_groups` is false, turn off device **d** if not already off.
6. If `large_meeting` is true, ensure device **b** is on.
7. Confirm all required devices are in their target states via `ready()`.

## Verification
- Device **c** is on if `training` is true.
- Device **e** is on if `presentation` is true.
- Device **x** is off if `remote_attendees` is false.
- Device **d** is off if `breakout_groups` is false.
- Device **b** is on if `large_meeting` is true.
- Breakout group configuration (a, b, f on; d, x, y off) is verified by the referenced skill when `breakout_groups` is true.

## Constraints / Guardrails
- Breakout group configuration is strictly delegated to `breakout-group-device-configuration` when `breakout_groups` is true.
- Other attributes (`training`, `presentation`, etc.) are only applied when `breakout_groups` is false.
- Device **a** remains untested for `presentation`/`training` interactions.

## Output
- Final on-list containing:
  - **c** (if `training` is true)
  - **e** (if `presentation` is true)
  - **b** (if `large_meeting` is true)
  - **a**, **b**, **f** (if `breakout_groups` is true, via referenced skill)
  - Excluding **d**, **x**, **y** (if `breakout_groups` is false or via referenced skill)
