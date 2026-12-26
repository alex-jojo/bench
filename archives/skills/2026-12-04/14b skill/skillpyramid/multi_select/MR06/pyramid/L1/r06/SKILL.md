---
name: multi-select-mr06-r06
description: |
  Configure devices for presentation with remote attendees, delegating to breakout group rules
---

# Presentation with Remote Attendees Setup

## Purpose
Toggle devices **d** and **f** on, and **c** off when `presentation` and `remote_attendees` are true, while delegating breakout group configurations to a shared skill.

## When to Use
When `presentation` is true and `remote_attendees` is true, and `breakout_groups` is true or false.

## Inputs / Expected Context
- Current booking attributes (`presentation`, `remote_attendees`, `breakout_groups`)
- Initial device state (on-list)
- Policy rules for breakout group device configuration

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device configuration]
2. If `breakout_groups` is false:
   - Turn on devices **d** and **f**
   - Turn off device **c**
3. Verify that all required devices are on and prohibited devices are off

## Verification
Confirm that:
- Devices **d** and **f** are on (unless overridden by breakout group rules)
- Device **c** is off (unless overridden by breakout group rules)
- No conflicting device states exist

## Constraints / Guardrails
- This skill delegates breakout group configurations to the shared `breakout-group-device-configuration` skill
- Assumes `presentation` and `remote_attendees` are true when this rule applies
- Does not handle `large_meeting` or `training` attributes directly

## Output
A device configuration state that satisfies both the base presentation/remote attendees rule and any applicable breakout group rules
