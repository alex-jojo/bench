---
name: multi-select-mr10-r06
description: |
  Enables projector (c) for large meetings with presentations while reusing universal room setup components
---

# Device Enablement for Large Meetings with Presentations

## Purpose
Configures projector for large meetings with presentations while reusing universal room setup components.

## When to Use
- When preparing a large meeting (large_meeting: true)
- When a presentation is required (presentation: true)
- When all attendees are present in person (remote_attendees: false)

## Inputs / Expected Context
- Room booking request with large_meeting, presentation, and remote_attendees attributes
- No specific device dependencies beyond shared components

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: large_meeting is true and presentation is true and remote_attendees is false | provides: foundational room setup]
2. Enable projector (c) to support presentation requirements
3. Confirm readiness with final check

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled via shared skill
- Projector (c) is enabled for presentation support
- No conditional exceptions based on attributes

## Constraints / Guardrails
- Requires universal room setup components from shared skill
- Only enables projector (c) for presentation support
- Must be used with large_meeting and presentation conditions

## Output
Confirmed setup with foundational lighting/occupancy and presentation-ready projector
