---
name: multi-select-mr02-r09
description: |
  Enable devices for training sessions with large groups and breakout groups using shared attribute logic
---

# Enable Devices for Training Sessions with Large Groups and Breakout Groups

## Purpose
Enable main lighting (a), door occupancy sign (b), and lectern amplification (e) when `training=true`, `large_meeting=true`, and/or `breakout_groups=true`, using shared attribute-based device enablement logic for b.

## When to Use
When a training session has:
- `training=true`
- `large_meeting=true` (requires enabling a and b)
- `breakout_groups=true` (requires enabling e)

## Inputs / Expected Context
- Task attributes: `training`, `large_meeting`, `breakout_groups`
- No other context (e.g., `presentation`, `remote_attendees`) is considered

## Workflow
1. If `training=true` and `large_meeting=true`:
   - Enable device a (Main lighting)
   - [reuse skill: enable-device-when-attribute | when: `large_meeting=true` | provides: enable device b]
2. If `training=true` and `breakout_groups=true`:
   - Enable device e (Lectern amplification)

## Verification
- Confirm device a is enabled ⇔ `training=true` and `large_meeting=true`
- Confirm device b is enabled ⇔ `large_meeting=true` (via shared skill)
- Confirm device e is enabled ⇔ `training=true` and `breakout_groups=true`

## Constraints / Guardrails
- Only enables devices a, b, e based on the specific training conditions
- Does not consider `presentation`, `remote_attendees`, or other attributes

## Output
A list of enabled devices [a, b, e] corresponding to the active conditions
