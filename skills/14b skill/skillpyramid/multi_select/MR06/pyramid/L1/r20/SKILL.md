---
name: multi-select-mr06-r20
description: |
  Provisional Skill for Room Setup with Breakout Group Handling
---

# Provisional Skill for Room Setup with Breakout Group Handling

## Purpose
Configure room devices based on meeting attributes, including breakout group requirements.

## When to Use
When setting up the room for a meeting with specific attributes (large_meeting, presentation, remote_attendees, training, breakout_groups).

## Inputs / Expected Context
- Current booking attributes (large_meeting, presentation, remote_attendees, training, breakout_groups)
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. **Large Meeting Check**: If `large_meeting` is false, ensure devices `x` and `y` are **off** (turn them off if they are on).
2. **Presentation/Remote/Training Check**: If `presentation`, `remote_attendees`, and `training` are all true, ensure devices `a`, `c`, and `e` are **on** (turn them on if they are off).
3. **Breakout Group Handling**: If `breakout_groups` is true, delegate to [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device toggles].

## Verification
Confirm that:
- Devices `x` and `y` are off when `large_meeting` is false.
- Devices `a`, `c`, and `e` are on when `presentation`, `remote_attendees`, and `training` are all true.
- Breakout group device configuration is applied correctly if `breakout_groups` is true (via reuse reference).
- No conflicting device states exist.

## Constraints / Guardrails
- This skill relies on the breakout-group-device-configuration skill for breakout group handling.
- Device configurations depend on combinations of up to two attributes.
- Cannot be used independently of other setup rules.

## Output
A device configuration state that satisfies both the base room setup rules and breakout group requirements for the current attribute combination.
