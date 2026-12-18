---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence to determine device requirements based on explicit attribute linkage.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device requirements

## Required devices
- **Device 'd' (Video conferencing terminal)**: Required when `remote_attendees` is true (MR01/R01, MR01/R04, MR01/R14, MR01/R17, MR01/R20). Excluded when `remote_attendees` is false (MR01/R06, MR01/R09).
- **Device 'c' (Projector)**: Required when `presentation` is true (MR01/R01, MR01/R02, MR01/R03, MR01/R04, MR01/R05, MR01/R13, MR01/R19). Excluded when `presentation` is false (MR01/R14, MR01/R17).
- **Device 'e' (Lectern amplification)**: Required when `training` is true (MR01/R01, MR01/R03, MR01/R05, MR01/R08, MR01/R10, MR01/R11, MR01/R16, MR01/R18) or `presentation` is true (MR01/R01, MR01/R02, MR01/R03, MR01/R04, MR01/R05, MR01/R13, MR01/R19).
- **Device 'f' (Shared whiteboard link)**: Required when `breakout_groups` is true (MR01/R01, MR01/R07, MR01/R14, MR01/R17). Excluded when `breakout_groups` is false (MR01/R03, MR01/R04, MR01/R06, MR01/R09, MR01/R10, MR01/R13, MR01/R16).
- **Device 'a' (Main lighting)**: Required when `large_meeting` is true (MR01/R02, MR01/R03, MR01/R04, MR01/R07, MR01/R10, MR01/R12, MR01/R13, MR01/R17, MR01/R19). No clear linkage for small meetings.
- **Device 'b' (Door occupancy sign)**: Required when `large_meeting` is true (MR01/R02, MR01/R03, MR01/R04, MR01/R07, MR01/R10, MR01/R12, MR01/R13, MR01/R17, MR01/R19) or `training` is true (MR01/R05, MR01/R08, MR01/R10, MR01/R11, MR01/R16, MR01/R18). No explicit rule for remote-only sessions.

## Excluded devices
- **Device 'x' (Background music)**: No clear attribute linkage (MR01/R06, MR01/R09, MR01/R13, MR01/R14, MR01/R16, MR01/R17).
- **Device 'y' (Decorative lights)**: No clear attribute linkage (MR01/R05, MR01/R06, MR01/R09, MR01/R12, MR01/R14, MR01/R17).

## Unresolved cases
- **Device 'a' (Main lighting)**: Required for large meetings but not explicitly confirmed for small meetings.
- **Device 'b' (Door occupancy sign)**: Required for large meetings and training sessions but not explicitly confirmed for remote-only sessions.
- **Device 'x' (Background music)** and **Device 'y' (Decorative lights)**: No evidence of necessity or exclusion.

# Implementation
1. Enable devices based on the above conditions in the order of priority: `remote_attendees` → `presentation` → `training` → `breakout_groups` → `large_meeting`.
2. Confirm the room is ready with `ready()` only after all required devices are enabled.
