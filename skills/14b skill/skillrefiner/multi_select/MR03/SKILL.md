---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### General Rules
- **Main lighting (a)**: Required when `large_meeting=true`. Unresolved for non-large meetings.
- **Door occupancy sign (b)**: Required when `large_meeting=true`. Unresolved for non-large meetings.
- **Projector (c)**: Required when `presentation=true`. Unresolved for non-presentations (e.g., R04).
- **Video conferencing terminal (d)**: Required when `remote_attendees=true` OR `training=true`. Conflicts exist (R10), but training overrides remote_attendees in positive examples.
- **Lectern amplification (e)**: Required when `presentation=true` OR `training=true`. Unresolved for non-presentations (e.g., R04).
- **Shared whiteboard link (f)**: Required when `breakout_groups=true` OR `remote_attendees=true` AND `presentation=true`. Conflicts exist (R05).
- **Background music (x)** and **Decorative lights (y)**: Excluded always.

### Training Session Rules (training=true)
- **Always enable**: `a`, `b`, `d`.
- **Enable if**: `large_meeting=true` → `e`; `presentation=true` → `c`; `breakout_groups=true` → `f`.

### Non-Training Session Rules (training=false)
- **Enable if**: `presentation=true` → `c`, `e`; `remote_attendees=true` → `d`; `large_meeting=true` → `a`, `b`; `remote_attendees=true` AND `presentation=true` → `f`.

## Key Observations
- **R03**: Confirms `d` is required for training=true even if `remote_attendees=false`.
- **R10**: Contradicts `d` for training=true and `remote_attendees=false`, but failure due to extra devices (not rule exclusion).
- **R05**: Confirms `f` is required for `remote_attendees=true` AND `presentation=true`, but also for `breakout_groups=true`.
- **R04**: Confirms `e` is required for training=true even if `presentation=false`.
- **R15**: Confirms `a` and `b` may be required beyond `large_meeting=true`.
