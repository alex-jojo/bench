---
name: multi-select-mr09-r07
description: |
  Provisional Skill for Instance R07 with Reuse Reference
---

# Provisional Skill for Instance R07

## Purpose
Provision devices for a training session with presentation and breakout groups, delegating video conferencing setup to a shared capability.

## When to Use
Triggered when `training=true`, `presentation=true`, `breakout_groups=true`, and `remote_attendees` is evaluated for video conferencing requirements.

## Inputs / Expected Context
- Observation of `training=true`, `presentation=true`, `breakout_groups=true`
- Evaluation of `remote_attendees` attribute

## Workflow
1. Enable devices `a` (Main lighting), `b` (Door occupancy sign), and `c` (Projector) directly.
2. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees=true | provides: video conferencing setup]

## Verification
- Confirm devices `a`, `b`, and `c` are enabled.
- Confirm device `d` is enabled only if `remote_attendees=true` via the reuse reference.

## Constraints / Guardrails
- Only applies to the observed configuration (`training=true`, `presentation=true`, `breakout_groups=true`)
- Device `d` is conditionally enabled based on `remote_attendees` via reuse reference
- Does not require `e`, `f`, `x`, or `y` in this configuration

## Output
Devices `a`, `b`, and `c` enabled, with `d` conditionally enabled via reuse reference based on `remote_attendees`
