---
name: multi-select-mr02-r11
description: |
  Provisional Skill for Room Setup (Instance R11) with breakout-group delegation
---

# Provisional Skill for Room Setup (Instance R11)

## Purpose
Handle room setup for bookings with `presentation`, `training`, `large_meeting`, and `breakout_groups` all true, delegating core breakout group requirements to a reusable skill.

## When to Use
When booking attributes include `presentation`, `training`, `large_meeting`, and `breakout_groups` all true.

## Inputs / Expected Context
- Observation of `presentation`, `training`, `large_meeting`, and `breakout_groups` all true in booking attributes.
- Current device states from initial observation.

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: core breakout group device setup]
2. Verify `presentation`, `training`, and `large_meeting` are also true in booking attributes.
3. If additional devices (e.g., `e`) require activation based on combined attributes, enable them after core breakout group setup.
4. Confirm final state with `ready()` call.

## Verification
- Final on-list must include `["a", "b"]` from breakout-group-device-control.
- Additional devices (e.g., `e`) must be on if required by combined attributes.
- `ready()` call must succeed after all configuration.

## Constraints / Guardrails
- Breakout group setup is delegated to breakout-group-device-control.
- Conflicts with other attributes (e.g., `remote_attendees`) are resolved by higher-level skills.
- This skill assumes breakout-group-device-control has already handled core device states.

## Output
- Devices `a`, `b`, and any attribute-specific devices (e.g., `e`) are on.
- All other devices are off.
- Room marked as ready (`ready()` call succeeds).
