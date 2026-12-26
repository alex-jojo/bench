---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **a** (Main lighting): Always required
- **b** (Door occupancy sign): Enable if `remote_attendees = false` (all in-person)
- **c** (Projector): Required if `presentation = true` or `remote_attendees = true`
- **d** (Video conferencing terminal): Required if `remote_attendees = true`
- **e** (Lectern amplification): Required if `training = true`
- **f** (Shared whiteboard link): Required if `breakout_groups = true`
- **x** (Background music): Required only if explicitly stated in the request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `training`, `large_meeting`, `remote_attendees`, `presentation`, and `breakout_groups` attributes.
2. Enable devices in this order: 
   - Enable **a** (Main lighting) always.
   - Check `remote_attendees = false` → enable **b** (Door occupancy sign).
   - Check `presentation = true` or `remote_attendees = true` → enable **c** (Projector).
   - Check `remote_attendees = true` → enable **d** (Video conferencing terminal).
   - Check `training = true` → enable **e** (Lectern amplification).
   - Check `breakout_groups = true` → enable **f** (Shared whiteboard link).
3. Verify final on-list matches required devices before calling ready(). If in doubt, omit devices not explicitly tied to the meeting attributes.
