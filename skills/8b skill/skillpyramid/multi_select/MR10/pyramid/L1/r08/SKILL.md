---
name: multi-select-mr10-r08
description: |
  Configures devices for training sessions with presentations and large groups, reusing shared lighting and occupancy setup
---

# Device Configuration for Training Sessions with Presentations and Large Groups

## Purpose
Sets up essential devices for training sessions involving presentations and large groups, leveraging shared room readiness components.

## When to Use
- When training is true
- When presentation is true
- When large_meeting is true
- Regardless of remote_attendees status

## Inputs / Expected Context
- Room booking request with training, presentation, and large_meeting attributes
- No specific dependency on breakout_groups or remote_attendees

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room readiness | provides: basic lighting and occupancy indication]
2. Enable projector (c) for visual content display
3. Activate lectern amplification (e) for audio support
4. Turn on video conferencing terminal (d) for potential remote participation
5. Confirm final setup with ready()

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled via shared skill
- Projector (c), lectern amplification (e), and video conferencing terminal (d) are explicitly enabled
- No conditional exceptions in device selection

## Constraints / Guardrails
- Requires all three core conditions (training, presentation, large_meeting) to be true
- Video conferencing terminal (d) remains optional despite being enabled in this trajectory
- Must follow shared skill's requirement to enable a and b before other devices

## Output
Confirmed device configuration for training sessions with presentations and large groups, including shared room readiness components
