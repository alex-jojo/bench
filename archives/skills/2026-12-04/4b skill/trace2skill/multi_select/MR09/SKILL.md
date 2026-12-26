---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Rules
- Device 'a': On if training is true or large_meeting is true
- Device 'b': On if training is true and remote_attendees is true
- Device 'f': On if breakout_groups is true or training is true; off if training is false and large_meeting is false
- Device 'd': On when remote_attendees is true
- Device 'c': On if breakout_groups is true
- Device 'x': On if large_meeting is true and training is true; off if breakout_groups is true
- Device 'y': On if large_meeting is true; off if remote_attendees is true
- Device 'g': On if large_meeting is true
- Device 'h': On if remote_attendees is true

### Prioritization
- Devices matching 2+ attributes (e.g., training + large_meeting) are prioritized
- Non-essential devices (e.g., 'e', 'y') are turned off if not required by any attribute

### Initial State Check
- Always verify device states from the booking observation
- Avoid redundant toggles of already correct devices

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify initial device states from the booking observation
2. Apply attribute-based rules to determine target states
3. Prioritize devices matching 2+ attributes (e.g., training + large_meeting)
4. Turn off non-essential devices not required by any attribute
5. Adjust devices one at a time, checking responses
6. Call ready() only after confirming all required devices are on and others are off
