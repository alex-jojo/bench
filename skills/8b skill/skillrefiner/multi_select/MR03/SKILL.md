---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device requirements

## Main lighting (a)
Enable when **training is true** or **large_meeting is true**.

## Door occupancy sign (b)
Enable when **large_meeting is true** or **remote_attendees is true**.

## Projector (c)
Enable when **presentation is true**.

## Video conferencing terminal (d)
Enable when **remote_attendees is true** or **training is true**.

## Lectern amplification (e)
Enable when **training is true** and **large_meeting is true** (presentation status irrelevant).

## Shared whiteboard link (f)
Enable when **breakout_groups is true**.

## Background music (x) and Decorative lights (y)
Always excluded.

# Conflicts and exceptions
- **Device e** requires **training** and **large_meeting**, not necessarily **presentation** (MR03/R19). 
- **Device d** is required for **training** even without **remote_attendees** (MR03/R03). 
- **Device e** is enabled when **training** and **large_meeting** are true, regardless of **presentation** (MR03/R16, MR03/R19).

