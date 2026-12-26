---
name: enable-video-conferencing-when-remote
description: |
  Enable video conferencing terminal (d) when remote attendees are present
---

# Enable Video Conferencing for Remote Attendees

## Purpose
Enable the video conferencing terminal (device d) to support remote participants in meetings or training sessions

## When to Use
When the booking includes remote attendees (remote_attendees = true)

## Inputs / Expected Context
- Observation of remote_attendees attribute set to true
- Access to device catalog with video conferencing terminal (d)

## Workflow
1. Check if remote_attendees is true
2. If true, enable device d using enable_device("d")

## Verification
Confirm device d is enabled in the on-list when remote_attendees is true

## Constraints / Guardrails
- Only applicable when remote_attendees is explicitly true
- Does not apply to in-person only meetings
- Does not require additional devices beyond d

## Output
Video conferencing terminal (d) enabled in the room configuration to support remote participants
