---
name: multi-select-mr08-r16
description: |
  Provisional Skill for Room Setup with Breakout Groups Handling
---

# Provisional Skill for Room Setup with Breakout Groups Handling

## Purpose
Delegate to the shared atomic operation of ensuring device f is on when breakout groups are required, while maintaining specific device configurations for presentations with remote attendees.

## When to Use
When `presentation` is true and `remote_attendees` is true, and optionally when `breakout_groups` is true.

## Inputs / Expected Context
- Observation of `presentation: true` and `remote_attendees: true` in the booking attributes.
- Observation of `breakout_groups: true` if applicable.

## Workflow
1. Check if `presentation` is true and `remote_attendees` is true.
2. If true, ensure devices **a, b, c, d** are on and **f** and **x** are off.
3. Check if `breakout_groups` is true.
4. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: ensure device f is on]
5. Confirm the final on-list matches the target state.

## Verification
- Devices **a, b, c, d** must be on when `presentation` and `remote_attendees` are true.
- Devices **f** and **x** must be off under the same conditions.
- Device **f** must be on when `breakout_groups` is true, regardless of other attributes.
- Task success depends on these conditions being met.

## Constraints / Guardrails
- This rule applies **only** when `presentation` and `remote_attendees` are true.
- The shared rule for `breakout_groups` is applied **only** when `breakout_groups` is true.
- Does not override other device rules for other attributes unless explicitly handled.
- No effect if `presentation` and `remote_attendees` are false.

## Output
- Devices **a, b, c, d** are on.
- Devices **f** and **x** are off (unless `breakout_groups` is true, in which case **f** is on).
