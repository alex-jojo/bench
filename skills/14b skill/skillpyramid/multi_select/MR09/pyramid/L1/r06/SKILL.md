---
name: multi-select-mr09-r06
description: |
  Provisional Skill for Instance R06 with shared video conferencing logic
---

# Provisional Skill for Instance R06

## Purpose
Provision devices for training sessions with breakout groups, delegating video conferencing activation to a shared rule.

## When to Use
Triggered for training sessions with breakout groups (`training=true` and `breakout_groups=true`), even when `remote_attendees=false`.

## Inputs / Expected Context
- Observation of `training: true`, `breakout_groups: true`, and `remote_attendees: false`
- Context from historical records showing successful device configurations

## Workflow
1. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees=true | provides: video conferencing activation]
2. Enable `a` (Main lighting) and `b` (Door occupancy sign) as always required
3. Enable `d` (Video conferencing terminal) for breakout groups (even when `remote_attendees=false`)

## Verification
Confirm `a`, `b`, and `d` are enabled in the on-list. Task success confirms these devices were required for this specific training configuration.

## Constraints / Guardrails
- Only applicable for training sessions with breakout groups
- Does not apply to meetings without breakout groups
- Video conferencing activation for remote attendees is handled separately

## Output
Room configured with main lighting, door occupancy sign, and video conferencing terminal for training with breakout groups
