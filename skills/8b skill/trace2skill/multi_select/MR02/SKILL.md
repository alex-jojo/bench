---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Applicability
- **Main lighting (a)**: Always required for basic room readiness.
- **Door occupancy sign (b)**: Never required. Do not enable unless explicitly stated in task attributes.
- **Video conferencing terminal (d)**: Required if `remote_attendees` is true.
- **Projector (c)**: Required if `presentation` is true and `large_meeting` is false.
- **Shared whiteboard link (f)**: Required if `breakout_groups` is true or (`training` = true and `remote_attendees` = true).
- **Lectern amplification (e)**: Required if `training` is true or `presentation` is true.
- **Decorative lights (y)**: Required only if the request explicitly mentions ambiance or decorative lighting.
- **Background music (x)**: Required if `large_meeting` is true and `presentation` is false.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Evaluate attributes**: Verify `training`, `large_meeting`, `presentation`, `remote_attendees`, and `breakout_groups` from the initial request.
2. **Enable devices sequentially**: 
   - Enable **main lighting (a)** first.
   - Enable **video conferencing terminal (d)** if `remote_attendees` is true.
   - Enable **projector (c)** if `presentation` is true and `large_meeting` is false.
   - Enable **shared whiteboard link (f)** if `breakout_groups` is true or (`training` and `remote_attendees` are both true).
   - Enable **lectern amplification (e)** if `training` or `presentation` is true.
   - Enable **decorative lights (y)** only if ambiance is explicitly requested.
   - Enable **background music (x)** if `large_meeting` is true and `presentation` is false.
3. **Validate**: Confirm all required devices are enabled and no unnecessary devices are present. Call `ready()` only after final verification and reward confirmation.
