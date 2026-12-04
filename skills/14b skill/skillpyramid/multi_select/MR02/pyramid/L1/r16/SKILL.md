---
name: multi-select-mr02-r16
description: |
  Provisional Skill for Room Setup with Breakout Group Reuse
---

# Provisional Room Setup with Breakout Group Handling

## Purpose
Provisional rule for activating devices **a, b, c, d** when `presentation` and `remote_attendees` are true, with delegation to breakout-group-device-control when `breakout_groups` is true.

## When to Use
When `presentation`:true and `remote_attendees`:true, and `breakout_groups` is false. If `breakout_groups`:true, this rule delegates to [reuse skill: breakout-group-device-control | when: breakout_groups=true | provides: enforce a/b on, others off].

## Inputs / Expected Context
- Observation of `presentation`:true and `remote_attendees`:true in booking attributes.
- Current device states from initial observation.
- Explicit check for `breakout_groups`:false to avoid conflict with breakout-group-device-control.

## Workflow
1. Verify `presentation`:true and `remote_attendees`:true in booking attributes.
2. Check if `breakout_groups`:true:
   - If true, [reuse skill: breakout-group-device-control | when: breakout_groups=true | provides: enforce a/b on, others off].
   - If false, proceed with original steps.
3. If `breakout_groups`:false:
   a. Turn on devices **a, b, c, d** if not already on.
   b. Turn off all other devices (**e, f, x, y**) if not already off.
   c. Confirm final state with `ready()` call.

## Verification
- If `breakout_groups`:true, verify final on-list is `["a", "b"]` via breakout-group-device-control.
- If `breakout_groups`:false, verify final on-list is `["a", "b", "c", "d"]` with others off.
- `ready()` must succeed in both cases.

## Constraints / Guardrails
- Only applies when `presentation` and `remote_attendees` are true.
- Explicitly excludes `breakout_groups`:true scenarios (delegated to breakout-group-device-control).
- Does not address `training`, `large_meeting`, or other attributes directly.

## Output
- Devices **a, b, c, d** on (if `breakout_groups`:false).
- Devices **a, b** on and others off (if `breakout_groups`:true).
- Room marked as ready via successful `ready()` call.
