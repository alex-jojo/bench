---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements
- **a** (Main lighting): Always required.
- **b** (Door occupancy sign): Required when large_meeting is true.
- **c** (Projector): Required when presentation is true.
- **d** (Video conferencing terminal): Required when remote_attendees is true.
- **e** (Lectern amplification): Required when training is true or presentation is true.
- **f** (Shared whiteboard link): Required when breakout_groups is true.
- **x** (Background music): Required when large_meeting is true and presentation is false.
- **y** (Decorative lights): Never required.

## Notes
- Devices like **b** and **x** are untested in some cases but follow derived rules from positive traces.
- Always enable **a** and **b** as fixed requirements.
- Avoid enabling **x** or **y** unless explicitly required by attributes.
