---
name: device-requirements-training-remote-presentation-breakout
description: |
  Configures room devices for training sessions with remote attendees, presentations, and breakout groups using shared setup
---

# Device Requirements for Training with Remote Attendees, Presentation, and Breakout Groups

## Purpose
Configures room devices for training sessions with remote attendees, presentations, and breakout groups using shared setup

## When to Use
- When **training** is true
- When **remote_attendees** is true
- When **presentation** is true
- When **breakout_groups** is true

## Inputs / Expected Context
- Room booking request
- **training**, **remote_attendees**, **presentation**, and **breakout_groups** attributes

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room preparation | provides: basic lighting and occupancy indication]
2. Enable **video conferencing terminal (d)** for remote attendees
3. Enable **projector (c)** for presentation
4. Enable **shared whiteboard link (f)** for breakout groups and training
5. Confirm readiness with final check

## Verification
- **d**, **c**, and **f** are enabled in the on-list
- Shared setup (**a**, **b**) is confirmed through reuse
- No conditional exceptions based on attributes

## Constraints / Guardrails
- **d**, **c**, and **f** are required for their respective attributes
- Shared setup (**a**, **b**) is always required through reuse
- Must enable shared setup before other devices
- **x** is explicitly excluded

## Output
Confirmed room configuration with video conferencing, projection, whiteboard, and basic lighting/occupancy indication
