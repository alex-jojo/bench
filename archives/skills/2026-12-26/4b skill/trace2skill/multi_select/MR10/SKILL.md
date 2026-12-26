---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

1. If `remote_attendees` is true, enable video conferencing terminal (d)
2. If `large_meeting` is true, enable main lighting (a) and door occupancy sign (b)
3. If `training` is true, enable projector (c) and lectern amplification (e)
4. If `presentation` is true, enable projector (c) and lectern amplification (e)
5. If `breakout_groups` is true, enable shared whiteboard link (f)
6. Always enable main lighting (a) for all events
7. Avoid enabling door occupancy sign (b) unless explicitly required by the booking attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `remote_attendees` → enable video conferencing terminal (d)
2. Check `large_meeting` → enable main lighting (a) and door occupancy sign (b)
3. Check `training` or `presentation` → enable projector (c) and lectern amplification (e)
4. Check `breakout_groups` → enable shared whiteboard link (f)
5. Confirm all required devices are enabled before calling ready()
