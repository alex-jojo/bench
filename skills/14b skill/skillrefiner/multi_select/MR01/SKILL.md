---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence. Evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) for each device before making changes.

## Procedure

1. Evaluate all booking attributes to determine device states according to the fixed setup policy:
   - When breakout_groups is true: 
     - Device 'a' must be on
     - Device 'd' must be off
   - When remote_attendees, large_meeting, or training is true: 
     - Devices 'a' and 'b' must be on
   - When presentation and large_meeting are both true: 
     - Devices 'a', 'b', 'c', and 'e' must be on
     - Devices 'd' and 'x' must be off
   - When presentation and remote_attendees are both true: 
     - Devices 'a', 'b', 'c', and 'd' must be on
     - Devices 'x' and 'y' must be off
   - When training is true: 
     - Device 'f' must be off
   - When breakout_groups is true: 
     - Device 'c' must be off
2. Systematically apply these rules to ensure all device states align with the current booking attributes before calling ready().