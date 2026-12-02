name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. **Always activate devices 'a' and 'b'** regardless of other attributes.
2. **Device 'f' is on iff breakout_groups is true**; **device 'e' is off iff breakout_groups is false**.
3. **If training is true**: turn on 'a', 'b', 'c', 'e'; turn off 'y'.
4. **If presentation is true**: require 'a', 'b', 'c' to be on; if remote_attendees is true, also require 'd' to be on.
5. **If remote_attendees is true**: turn on 'b', 'd', 'e'; turn off 'x' and 'y' if not already.
6. **If breakout_groups is true**: turn on 'c', 'e'; turn off 'x', 'y' and 'f' if not already.
7. **Verify all devices against all applicable attributes** before calling ready(), even if initial states appear correct.
8. **If large_meeting is true**: ensure additional capacity devices (e.g., 'd', 'x') are on if needed for remote_attendees.

### Guardrails
- Explicitly check breakout_groups requirements even if devices aren't in initial on-list.
- Do not assume partial attribute matches cover overlapping policy requirements.
- Confirm full compliance with all attributes before finalizing with ready().