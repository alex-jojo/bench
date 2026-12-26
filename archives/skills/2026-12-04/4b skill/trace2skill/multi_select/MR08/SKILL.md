---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Always preserve devices in initial_on list unless adjusted by attributes. For breakout_groups: device y must be on, devices d and f must be off. For training: device e must be on. For large_meeting: device f must be on. For remote_attendees: device x must be on. For presentation: device a must be on. Always turn off devices that are initially on but not required by attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check current device states against initial_on list.
2. For each device:
   a. Apply attribute-based on/off rules (e.g., training → e on, breakout_groups → y on, d/f off).
   b. Only adjust if current state differs from target.
3. After adjustments, verify all required devices are on and others are off.
4. Call ready() only when all required devices match booking state.


## references

### applicability-evidence.md
Contains detailed rules for breakout_groups and edge cases for device conflicts.