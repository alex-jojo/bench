mr10-policy
---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence and verify all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) against device requirements.

## Procedure
1. Apply explicit attribute-based rules:
   - training=True → devices 'a','b' ON
   - large_meeting=True → devices 'a','b','c' ON, 'd','x' OFF
   - breakout_groups=True → devices 'x','y' OFF
   - remote_attendees=True → devices 'a','b','c','d' ON
   - presentation=True → device 'a' ON
   - large_meeting=False → device 'd' ON
2. Always verify breakout_groups status and adjust devices accordingly
3. Only modify devices explicitly listed in policy requirements
4. Confirm final state matches policy requirements before calling ready()

