---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

1. Check the current booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) and apply predefined policy rules mapping attributes to device states (e.g., breakout_groups=true requires devices f/y on, devices a/b off).
2. Only modify devices explicitly required by the policy for the current attributes; leave all other devices in their initial state unless explicitly mandated by the policy.
3. When breakout_groups is true, enforce guardrails: devices f/y must remain on regardless of other attributes.
4. Validate final state matches attribute-driven policy before calling ready()