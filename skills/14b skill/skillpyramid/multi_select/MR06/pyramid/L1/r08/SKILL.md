---
name: multi-select-mr06-r08
description: |
  Provisional Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Delegation

## Purpose
Configure devices for training sessions with remote attendees, delegating breakout group device logic to a shared skill.

## When to Use
When `training: true` and `remote_attendees: true`, and `breakout_groups: false` (original use case). Also when `breakout_groups: true` (via delegation).

## Inputs / Expected Context
- Booking attributes: `training`, `remote_attendees`, `breakout_groups`
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device configuration]
2. If `breakout_groups: false`, proceed with original rules:
   - Turn on devices `a` and `b`
   - Turn off device `f`
   - Leave devices `d` and `e` in their current state (may be always-on or tied to `large_meeting: true`)

## Verification
Confirm:
- Devices `a` and `b` are on when `training: true` and `remote_attendees: true`
- Device `f` is off under the same conditions
- Breakout group configuration is handled by the shared skill when applicable

## Constraints / Guardrails
- Only applies to scenarios with `training: true` and `remote_attendees: true`
- Breakout group logic is delegated to the shared skill
- Device `f` state depends on `remote_attendees` attribute

## Output
A device configuration state satisfying both original room setup rules and breakout group requirements (when applicable)
