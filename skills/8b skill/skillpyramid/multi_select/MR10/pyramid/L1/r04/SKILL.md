---
name: multi-select-mr10-r04
description: |
  Skill: Device Selection for Large Meetings with Remote Attendees and Presentations using foundational setup
---

# Device Selection for Large Meetings with Remote Attendees and Presentations

## Purpose
Enables device configuration for large meetings with remote attendees and presentations by reusing foundational room setup.

## When to Use
- When preparing a large meeting (`large_meeting` is true)
- When some attendees join remotely (`remote_attendees` is true)
- When a presentation is planned (`presentation` is true)
- When no training session is involved (`training` is false)
- When attendees stay as one group (`breakout_groups` is false)

## Inputs / Expected Context
- Room booking request with `large_meeting`, `remote_attendees`, `presentation`, `training`, and `breakout_groups` attributes
- Precondition: "main-lighting-and-door-sign" skill must be enabled first

## Workflow
1. [reuse skill: main-lighting-and-door-sign | provides: basic room setup]
2. Enable Projector (c) and Lectern amplification (e) for presentation (true)
3. Enable Video conferencing terminal (d) for remote_attendees (true)

## Verification
- "main-lighting-and-door-sign" skill is enabled in the on-list
- Projector (c), Lectern amplification (e), and Video conferencing terminal (d) are enabled based on their conditions
- No extraneous devices are included

## Constraints / Guardrails
- Requires "main-lighting-and-door-sign" as a prerequisite
- Cannot omit foundational setup devices
- Only enables devices explicitly tied to attributes (presentation, remote_attendees)
- Does not support ambient devices like background music (x) or decorative lights (y)

## Output
Confirmed device configuration for large meetings with remote attendees and presentations
