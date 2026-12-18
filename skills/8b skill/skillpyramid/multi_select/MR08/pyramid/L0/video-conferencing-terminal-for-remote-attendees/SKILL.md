---
name: video-conferencing-terminal-for-remote-attendees
description: |
  Enables the video conferencing terminal (device d) specifically for scenarios involving remote attendees.
---

# Video Conferencing Terminal for Remote Attendees

## Purpose
Enables the video conferencing terminal (device d) specifically for scenarios involving remote attendees.

## When to Use
- When `remote_attendees` is true, regardless of other attributes.

## Inputs / Expected Context
- A request indicating that some attendees will join remotely (`remote_attendees = true`).

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal]
2. Enable device `d` (Video Conferencing Terminal) when `remote_attendees` is true.
3. No additional devices are required for this atomic capability.

## Verification
- Confirm device `d` is enabled in the on-list when `remote_attendees` is true.
- Ensure no other devices are enabled as part of this specific rule.

## Constraints / Guardrails
- Only applies when `remote_attendees` is explicitly true.
- Does not override other device rules tied to different attributes (e.g., `training`, `large_meeting`).

## Output
- Device `d` is enabled, indicating the room is configured for remote participation.
