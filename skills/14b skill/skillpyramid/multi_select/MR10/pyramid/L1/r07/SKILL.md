---
name: multi-select-mr10-r07
description: |
  Provisional Skill: Training with Breakout Groups with Reuse
---

# Training with Breakout Groups with Reuse

## Purpose
Provide a training-specific rule set for enabling devices when breakout groups are required, while reusing the video conferencing terminal activation rule for remote attendees.

## When to Use
Triggered when a training session includes breakout groups (`training=true` and `breakout_groups=true`).

## Inputs / Expected Context
- `training=true`
- `breakout_groups=true`
- Optional: `remote_attendees=true` (handled via reuse)
- Excluded: `presentation=true` (not required to enable projector)

## Workflow
1. Enable `Main lighting` (a) for all training sessions
2. Enable `Door occupancy sign` (b) when `training=true`
3. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: enable device d]

## Verification
- Confirm devices `a` and `b` are in the final on-list
- Ensure `d` is enabled only when `remote_attendees=true`
- Validate that `d` is not enabled for breakout groups unless `remote_attendees=true`

## Constraints / Guardrails
- Only applies to training sessions with breakout groups
- Does not require projector for presentations
- Reuse reference for `d` only applies when `remote_attendees=true`

## Output
Room configuration with devices `a` and `b` enabled for training with breakout groups, with `d` enabled via reuse when remote attendees are present.
