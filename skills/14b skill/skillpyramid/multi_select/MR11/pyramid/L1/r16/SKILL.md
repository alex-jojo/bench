---
name: multi-select-mr11-r16
description: |
  Configure presentation devices with remote attendees, delegating breakout group settings
---

# Presentation with Remote Attendees Configuration

## Purpose
Ensure devices a, b, c, and d are on when presentation and remote_attendees are true, while delegating breakout group device configuration to a shared skill

## When to Use
Triggered when booking attributes `presentation: true` and `remote_attendees: true`

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes `presentation: true` and `remote_attendees: true`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device state management]
2. Turn on devices **a**, **b**, **c**, and **d** if not already on
3. Ensure devices **x** and **y** are off (if not already off)
4. Confirm all required devices are in their target states

## Verification
- Devices **a**, **b**, **c**, and **d** must be on
- Devices **x** and **y** must be off
- Breakout group configuration is handled by the shared skill when needed

## Constraints / Guardrails
- This configuration applies **only** when `presentation: true` and `remote_attendees: true`
- Breakout group configuration is handled separately through the shared skill
- Other attributes (e.g., `training`, `large_meeting`) may require additional device adjustments

## Output
- Final on-list containing **a**, **b**, **c**, **d** and excluding **x**, **y**
