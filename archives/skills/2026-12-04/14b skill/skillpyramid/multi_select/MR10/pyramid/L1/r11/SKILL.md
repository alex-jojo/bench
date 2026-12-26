---
name: multi-select-mr10-r11
description: |
  Provisional Skill: Room Setup for Training with Presentation and Large Meeting
---

# Breakout Group Device Activation and Training Setup

## Purpose
Configure room devices for training sessions with presentations and large meetings, delegating breakout group activation to a shared skill.

## When to Use
- When `training=true`, `presentation=true`, and `large_meeting=true` with `remote_attendees=false` (as observed in R11).

## Inputs / Expected Context
- Booking attributes: `training=true`, `presentation=true`, `large_meeting=true`, `remote_attendees=false`.
- Initial state: `["a","c","f","y"]` (from R11.booking.initial_on).

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensure a and b are on]
2. If `training` is true and `presentation` is true:
   - Turn on devices `b`, `d`, and `e` if not already on.
3. If `remote_attendees` is false and `breakout_groups` is false:
   - Turn off devices `c`, `f`, and `y` if not already off.

## Verification
- Confirm `on-list` includes `["a","b","d","e"]` (as in R11.steps[6].observation.on).
- Ensure `c`, `f`, and `y` are off when `remote_attendees=false` and `breakout_groups=false`.

## Constraints / Guardrails
- This workflow assumes `breakout_groups=false` in the observed case (R11), so Step 1 is conditional and may not execute.
- Device `a` is retained from initial state (possibly always-on for presentations) unless `breakout_groups=true` triggers Step 1.

## Output
- Final on-list: `["a","b","d","e"]` (as achieved in R11).
