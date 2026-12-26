---
name: multi-select-mr07-r04
description: |
  Provisional Skill for Instance R04 with lighting delegation
---

# Provisional Skill for Instance R04

## Purpose
Provisional configuration for R04 scenario with delegated main lighting activation

## When to Use
When preparing for a training session with remote attendees and breakout groups, requiring specific device configurations

## Inputs / Expected Context
- Training session (training=true)
- Remote attendees (remote_attendees=true)
- Breakout groups (breakout_groups=true)
- Available devices: a, b, d, e, f

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room configuration | provides: main lighting activation]
2. Enable video conferencing terminal (d) for remote attendees
3. Enable lectern amplification (e) for training sessions
4. Enable shared whiteboard link (f) for breakout groups
5. Enable door occupancy sign (b) for small groups or breakout groups
6. Confirm all required devices (a, b, d, e, f) are enabled in on-list
7. Call ready() to finalize configuration

## Verification
- On-list contains required devices a, b, d, e, f
- Excluded devices x (background music) and y (decorative lights) are not present
- Main lighting activation confirmed through reuse reference
- All reward-earning devices are enabled

## Constraints / Guardrails
- Main lighting activation is managed by separate skill
- Cannot modify device a after initial enablement
- Must follow specific attribute-based rules for other devices
- Final on-list must match exact required configuration

## Output
- Complete device configuration for R04 scenario
- Verified room readiness through proper device activation
- Task success confirmed with correct on-list composition
