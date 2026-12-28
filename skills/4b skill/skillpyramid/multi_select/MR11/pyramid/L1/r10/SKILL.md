---
name: multi-select-mr11-r10
description: |
  **Provisional Skill:**
---

Provides devices for training sessions with small groups, breakout groups, and presentation needs.

# Multi-Select - MR11-R10

## Purpose
Enables devices for training sessions with small groups, breakout groups, and presentation requirements.

## When to Use
When training is true, breakout_groups is true, and presentation is true.

## Inputs / Expected Context
- training: true
- breakout_groups: true
- presentation: true
- large_meeting: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]  
[enable_device: f]  

## Verification
Confirm successful `ready()` call after enabling devices a, b, c, e (via reuse) and f.

## Constraints / Guardrails
- Only enables devices a, b, c, e (from reuse) and f when conditions are met.
- Does not enable video conferencing terminal (d) when remote_attendees is false.

## Output
Enabled devices: a (Main lighting), b (Door occupancy sign), c (Projector), e (Lectern amplification), and f (Shared whiteboard link).
