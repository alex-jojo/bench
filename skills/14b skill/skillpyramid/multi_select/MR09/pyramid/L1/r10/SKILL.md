---
name: multi-select-mr09-r10
description: |
  Provisional Skill for Instance R10 with Reuse Reference
---

# Provisional Skill for Instance R10

## Purpose
Configure room devices for scenarios with presentation, training, and remote attendees by enabling projector, video conferencing, and lectern amplification

## When to Use
When a booking has presentation=true, training=true, and remote_attendees=true attributes

## Inputs / Expected Context
- Observation of attributes: presentation=true, training=true, remote_attendees=true
- Access to device catalog with devices c (Projector), d (Video conferencing terminal), e (Lectern amplification)
- Access to reuse skill: enable-video-conferencing-when-remote

## Workflow
1. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: Enable device d]
2. Enable device c (Projector) when presentation is true
3. Enable device e (Lectern amplification) when training is true

## Verification
Confirm devices c, d, and e are enabled in the on-list with task success

## Constraints / Guardrails
- Only applies to scenarios with presentation, training, and remote attendees attributes
- Does not require devices f, x, or y
- Main lighting (a) and Door occupancy sign (b) may be context-dependent but not required here

## Output
Enabled devices c, d, and e with successful room configuration for presentation, training, and remote attendees scenario
