---
name: multi-select-mr06-r17
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Handling

## Purpose
Configure room devices based on booking attributes, with special delegation for breakout group scenarios.

## When to Use
When handling room setup for meetings with attributes: presentation, remote_attendees, large_meeting, training, and breakout_groups.

## Inputs / Expected Context
- Current booking attributes (presentation, remote_attendees, large_meeting, training, breakout_groups)
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device setup]
2. If breakout_groups is false, apply attribute-specific rules:
   - Turn on device `a` when presentation is true
   - Turn on device `d` when remote_attendees is true
   - Turn on devices `b` and `c` when large_meeting is true
   - Turn off device `e` when training is false

## Verification
Confirm that:
- Breakout group configuration is applied if breakout_groups is true
- Device `a` is on when presentation is true
- Device `d` is on when remote_attendees is true
- Devices `b` and `c` are on when large_meeting is true
- Device `e` is off when training is false

## Constraints / Guardrails
- Breakout group configuration must be handled by dedicated skill
- Original rules apply only when breakout_groups is false
- Device `e` off state for training=false remains untested
- Device `b` and `c` on state for large_meeting=true is inferred

## Output
A device configuration state that satisfies either breakout group requirements or standard meeting requirements based on booking attributes
