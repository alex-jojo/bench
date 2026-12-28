---
name: multi-select-mr11-r14
description: |
  **Provisional Skill:**
---

Provides a reusable setup for training sessions with small in-person groups, delegating device enablement to a fixed configuration for large meetings when applicable.

# Provisional Skill: Training with Small In-Person Group

## Purpose
Enables essential devices for training sessions with small in-person groups, with optional delegation to a fixed setup for large meetings.

## When to Use
When training is true, remote_attendees is false, breakout_groups is false, and large_meeting is false.

## Inputs / Expected Context
- training: true
- remote_attendees: false
- breakout_groups: false
- large_meeting: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]  
[reuse skill: multi-select-mr11-r14 | when: training=true and large_meeting=false and breakout_groups=false | provides: a, b, c]

## Verification
Confirm that devices a (Main lighting), b (Door occupancy sign), and c (Projector) are enabled. Ensure no unnecessary devices (e.g., e, d, f, x) are activated.

## Constraints / Guardrails
- Only enable devices explicitly required by the attributes.
- Do not override the fixed setup policy for large meetings.
- Ensure no duplicate device enablements.

## Output
Enabled devices: a, b, c (and optionally e if large_meeting is true).
