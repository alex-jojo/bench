---
name: enable-video-conferencing-for-remote-attendees
description: |
  Enable video conferencing terminal (d) when remote attendees are present
---

# Enable Video Conferencing for Remote Attendees

## Purpose
Enable device d (Video conferencing terminal) exactly when remote_attendees attribute is true

## When to Use
When the booking includes remote participants (remote_attendees = true)

## Inputs / Expected Context
Observation of remote_attendees = true in the request attributes

## Workflow
[reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: device-d-activation]
1. Confirm device "d" is enabled through the reused capability

## Verification
Confirm device "d" appears in the final on-list when remote_attendees = true

## Constraints / Guardrails
- Only applicable when remote_attendees = true
- Does not consider other attributes (presentation, training, etc.)
- Must not be combined with other device rules in this atomic skill

## Output
Device "d" (Video conferencing terminal) enabled in the room setup
