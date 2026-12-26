---
name: multi-select-mr05-r14
description: |
  Enable lectern amplification with lighting/occupancy reuse for training breakouts
---

# Enable Lectern Amplification with Lighting/Occupancy Reuse

## Purpose
Enable lectern amplification (e) while reusing core lighting/occupancy setup for large meetings when training, large_meeting, and breakout_groups are all true

## When to Use
Triggered when booking includes training=true, large_meeting=true, and breakout_groups=true

## Inputs / Expected Context
- Observation of training=true, large_meeting=true, breakout_groups=true
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: devices a and b enabled]
2. Enable device e (Lectern amplification)
3. Confirm devices a, b, and e are on the list before calling ready()

## Verification
- Devices a, b, and e must be present in the final on-list
- Reuse reference must be called before enabling device e
- No reward is given for enabling these devices if any of training=true, large_meeting=true, or breakout_groups=true conditions are unmet

## Constraints / Guardrails
- Only applies when all three conditions (training, large_meeting, breakout_groups) are true
- Does not consider other attributes (presentation, remote_attendees, etc.)
- Cannot be used as a standalone solution for meetings with other specific requirements

## Output
Devices a (Main lighting), b (Door occupancy sign), and e (Lectern amplification) enabled and included in the final on-list
