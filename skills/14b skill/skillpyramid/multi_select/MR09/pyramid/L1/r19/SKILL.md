---
name: multi-select-mr09-r19
description: |
  Provisional Skill for Instance R19 with Reuse Reference
---

# Provisional Skill for Instance R19

## Purpose
Provisional configuration for a meeting with specific attributes (large_meeting=true, training=true, presentation=true, breakout_groups=false, remote_attendees=false), ensuring required devices are enabled based on observed patterns.

## When to Use
Triggered when the booking has `large_meeting=true`, `training=true`, `presentation=true`, `breakout_groups=false`, and `remote_attendees=false`, as observed in episode R19.

## Inputs / Expected Context
- Observation of `large_meeting=true`, `training=true`, `presentation=true`, `breakout_groups=false`, and `remote_attendees=false`
- Historical success with on-list: [a,b,c,d,e]

## Workflow
1. Enable device `a` (Main lighting) for `large_meeting=true`.
2. Enable device `b` (Door occupancy sign) for `large_meeting=true`.
3. Enable device `c` (Projector) for `presentation=true`.
4. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees=true | provides: Enable device d for remote attendees]
5. Enable device `e` (Lectern amplification) for `training=true` or `presentation=true`.

## Verification
Confirm on-list contains [a,b,c,d,e] for the specified attributes. Device `d` is enabled via reuse reference only when `remote_attendees=true`, which is not the case here but documented as a reusable rule.

## Constraints / Guardrails
- Does not apply to meetings with `remote_attendees=true` (reuse reference handles this case).
- Assumes `d` is required for `training=true` or `presentation=true` when `remote_attendees=false` (requires further validation).

## Output
Device configuration [a,b,c,d,e] enabled for the specified meeting attributes.
