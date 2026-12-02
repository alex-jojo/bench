name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence and prioritize attribute-based device dependencies.

## Procedure
1. Check all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) for device state requirements.
2. Always leave devices 'a' and 'b' on regardless of attributes (Cluster 2).
3. When breakout_groups is true, turn on device 'a' and turn off devices 'd' and 'x' (Cluster 0).
4. For large_meeting=true, ensure devices 'a','b','c','e' are on and 'd','x' are off (Cluster 3).
5. If training and presentation are both true, require 'a','b','c' to be on and all others off (Cluster 1).
6. Never turn off devices that start in the correct state (Cluster 102).
7. Verify final device states match target configurations before calling ready (Cluster 101).

