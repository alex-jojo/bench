---
name: multi-select-mr11-r11
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Skill for Room Setup with Breakout Group Delegation

## Purpose
Configure room devices for scenarios involving training, large meetings, and breakout groups by delegating breakout group-specific settings to a shared skill while handling other attributes locally.

## When to Use
Triggered when `training` and `large_meeting` are both true, and `breakout_groups` is true. Delegates breakout group configuration to the shared skill and ensures training/large-meeting requirements are met.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `training`, `large_meeting`, and `breakout_groups` all true

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: ensures a/b/f on and d/x/y off]
2. Confirm devices `a` (for training) and `f` (for large meetings) are on (already ensured by the breakout group configuration).
3. Validate that the final on-list includes `a`, `b`, and `f` and excludes `d`, `x`, and `y`.

## Verification
- Devices `a`, `b`, and `f` must be on (ensured via breakout group configuration).
- Devices `d`, `x`, and `y` must be off (ensured via breakout group configuration).
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This skill applies **only** when `training`, `large_meeting`, and `breakout_groups` are all true.
- Breakout group configuration is entirely delegated to `breakout-group-device-configuration`.
- Other attributes (e.g., `presentation`, `remote_attendees`) are not addressed here and may require separate skills.

## Output
- Final on-list containing `a`, `b`, and `f` and excluding `d`, `x`, and `y`.
