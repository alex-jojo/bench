---
name: multi-select-mr11-r09
description: |
  Provisional Skill for Instance R09 with breakout group configuration reuse
---

# Provisional Skill for Instance R09

## Purpose
Handle device configuration for presentation/large-meeting scenarios and delegate breakout group setup to a shared skill.

## When to Use
Triggered when `presentation` and `large_meeting` are both true, and `remote_attendees` is false.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `presentation` = true, `large_meeting` = true, `remote_attendees` = false
- Optional: `breakout_groups` status (if true, delegates to shared skill)

## Workflow
1. If `breakout_groups` is true:
   [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: configure breakout group devices]
2. When `presentation` and `large_meeting` are both true:
   - Ensure devices **a, b, c, e** are on
3. When `remote_attendees` is false:
   - Ensure device **d** is off
4. When `breakout_groups` is false:
   - Ensure device **x** is off (retained original rule)

## Verification
- Devices **a, b, c, e** must be on (if `presentation` and `large_meeting` are true)
- Device **d** must be off (if `remote_attendees` is false)
- Device **x** must be off (if `breakout_groups` is false)
- Breakout group configuration is validated through the shared skill when applicable

## Constraints / Guardrails
- This skill handles only the specific conditions observed in R09
- Breakout group configuration is delegated to the shared skill when `breakout_groups` is true
- Other attributes like `training` are not tested in this context

## Output
- Final on-list containing **a, b, c, e** (if `presentation` and `large_meeting` are true)
- Device **d** off (if `remote_attendees` is false)
- Device **x** off (if `breakout_groups` is false)
- Breakout group configuration validated through reuse reference when applicable
