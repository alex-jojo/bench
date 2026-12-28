---
name: multi-select-mr11-r08
description: |
  Provisional Skill: Required Devices for Training with Breakout Groups (Small, In-Person)
---

# Provisional Skill: Required Devices for Training with Breakout Groups (Small, In-Person)

## Purpose
Provides a reusable setup for training sessions with breakout groups, delegating to a fixed configuration for large meetings when applicable.

## When to Use
When training is true, breakout_groups is true, and large_meeting is false.

## Inputs / Expected Context
- training: true
- breakout_groups: true
- large_meeting: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: multi-select-mr11-r08 | when: training=true and breakout_groups=true and large_meeting=false | provides: a, e, f]

## Verification
- Confirm devices a, e, and f are enabled when breakout_groups is true and large_meeting is false.
- Ensure no extraneous devices (b, c, d, y) are enabled in this context.

## Constraints / Guardrails
- Only enable devices a, e, and f when breakout_groups is true and large_meeting is false.
- Do not override the fixed configuration for large meetings with breakout_groups=false.

## Output
Enabled devices: a (Main lighting), e (Lectern amplification), and f (Shared whiteboard link) for training with breakout groups.
