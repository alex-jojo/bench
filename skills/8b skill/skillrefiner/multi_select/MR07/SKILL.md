---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence. All devices start off. Enable one device at a time. The on-list shows every enabled ID. Repeating an ID or sending an invalid call leaves the list unchanged.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device requirements

## Main lighting (a)
Always required. Enable when large_meeting is true or when training is true. Confirmed in MR07/R02, MR07/R06, MR07/R07, MR07/R09, MR07/R13, MR07/R18.

## Door occupancy sign (b)
Required when large_meeting is true. Confirmed in MR07/R02, MR07/R06, MR07/R07, MR07/R17, MR07/R18. No direct attribute link in MR07/R05, MR07/R09, MR07/R13, but enabled in all large_meeting traces.

## Projector (c)
Required when presentation is true. Confirmed in MR07/R02, MR07/R06, MR07/R07, MR07/R09, MR07/R13, MR07/R16. Excluded when presentation is false (MR07/R05, MR07/R19).

## Video conferencing terminal (d)
Required when remote_attendees is true. Confirmed in MR07/R02, MR07/R03, MR07/R04, MR07/R05, MR07/R10, MR07/R14, MR07/R15, MR07/R19. Excluded when remote_attendees is false (MR07/R03, MR07/R15).

## Lectern amplification (e)
Required when training is true. Confirmed in MR07/R02, MR07/R03, MR07/R04, MR07/R05, MR07/R06, MR07/R07, MR07/R08, MR07/R10, MR07/R12, MR07/R13, MR07/R15, MR07/R18. Also enabled when large_meeting is true (MR07/R17) but not explicitly tied to this attribute.

## Shared whiteboard link (f)
Required when breakout_groups is true. Confirmed in MR07/R06, MR07/R07, MR07/R08, MR07/R11, MR07/R19. Excluded when breakout_groups is false (MR07/R02, MR07/R05, MR07/R13).

## Background music (x) and Decorative lights (y)
Never required. Excluded in all traces (MR07/R04, MR07/R12, MR07/R14, MR07/R16, MR07/R19, MR07/R20).

# Conflicts and unresolved cases
- Device b (door sign) is required for large_meeting but not explicitly tied to any other attribute.
- Device e (amplification) is required for training but also enabled in large_meeting traces (MR07/R17) without explicit linkage.
- Device f (whiteboard) is required for breakout_groups and training, but its necessity for training is untested in some cases (MR07/R05).

# Implementation
Enable devices in this order:
1. a (Main lighting) always
2. b (Door occupancy sign) if large_meeting is true
3. c (Projector) if presentation is true
4. d (Video conferencing terminal) if remote_attendees is true
5. e (Lectern amplification) if training is true
6. f (Shared whiteboard link) if breakout_groups is true

Call ready() after enabling all required devices.
