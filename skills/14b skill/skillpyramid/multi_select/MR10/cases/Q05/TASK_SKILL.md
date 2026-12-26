# Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for bookings with remote participants (remote_attendees = true) by enabling required devices according to the venue's fixed setup policy.

## Possible Strategies
1. Identify devices required based on explicit policy rules for remote_attendees = true
2. Enable each required device exactly once
3. Confirm room readiness with ready() command after all required devices are enabled

## Retrieved Lessons
- The "enable-video-conferencing-for-remote-attendees" skill confirms device d (Video conferencing terminal) is required when remote_attendees = true
- Historical records show that other devices (a, b, e) were enabled in training sessions but not explicitly tied to remote_attendees attribute
- Policy explicitly prohibits assuming device requirements based on name similarity

## Execution Checklist
1. Confirm remote_attendees = true in current booking attributes
2. Enable device d (Video conferencing terminal) using enable_device("d")
3. Verify no other devices are required based on current attributes (presentation = false, training = false, large_meeting = false, breakout_groups = false)
4. Call ready() to confirm room readiness

## Cautions
- Do not enable devices not explicitly required by the policy rules
- Verify no extra devices are enabled beyond what's required by the attributes
- The policy may require different devices for training sessions, but this is not applicable here
- Always follow explicit rules rather than making assumptions based on device names

Current observations and environment feedback always override this skill.