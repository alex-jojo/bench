---
name: multi-select-mr11-r12
description: |
  Provisional Skill for Room Setup with Breakout Group Reuse
---

# Provisional Room Setup with Breakout Group Configuration

## Purpose
Configure room devices based on booking attributes, including breakout group requirements via reuse.

## When to Use
Triggered when the booking attribute `presentation` is true, `training` is true, or `breakout_groups` is true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes (`presentation`, `training`, `breakout_groups`)

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device setup]
2. If `presentation` is true:
   - Turn on devices **a** and **b** if not already on.
   - Turn off devices **f** and **y** if not already off.
3. If `training` is true:
   - Turn on device **c** if not already on.

## Verification
- When `presentation` is true: Devices **a**, **b** on; **f**, **y** off.
- When `training` is true: Device **c** on.
- No other device state changes are required for these conditions.

## Constraints / Guardrails
- This skill handles only `presentation`, `training`, and `breakout_groups` conditions.
- Other attributes (e.g., `large_meeting`, `remote_attendees`) are managed in separate skills.
- The breakout group configuration is strictly delegated to the `breakout-group-device-configuration` skill.

## Output
- Final on-list containing:
  - **a**, **b**, **c** (if applicable) when `presentation` or `training` is true.
  - **a**, **b**, **f** when `breakout_groups` is true (via reuse).
  - Excluding **d**, **x**, **y** when `breakout_groups` is true or `presentation` is true.
