---
name: multi-select-mr11-r15
description: |
  Provisional Skill: Large Meeting Requirements and Breakout Group Delegation
---

# Breakout Group Setup and Large Meeting Requirements

## Purpose
Handle large meeting device requirements and delegate breakout group configuration to a specialized skill.

## When to Use
Triggered when `large_meeting` is true or `breakout_groups` is true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes for `large_meeting` and `breakout_groups`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device setup]
2. When `large_meeting` is true:
   - Ensure devices `d`, `f`, and `x` remain **on** (initial state in R15)
   - Avoid turning them off as this may violate implicit rules
3. For unresolved combinations (e.g., `large_meeting` and `breakout_groups` both true), follow the breakout group configuration first, then verify large meeting requirements.

## Verification
- Breakout group configuration: Devices **a**, **b**, **f** on; **d**, **x**, **y** off (via reused skill)
- Large meeting configuration: Devices **d**, **f**, **x** must remain on
- No conflicts between breakout group and large meeting rules (unless explicitly tested)

## Constraints / Guardrails
- Breakout group configuration is **delegated** to the `breakout-group-device-configuration` skill
- Large meeting rules remain **unverified** but follow initial state observations
- Unresolved cases (e.g., simultaneous `large_meeting` and `breakout_groups`) require further testing

## Output
- Final on-list reflecting both breakout group configuration (via reuse) and large meeting requirements (if applicable)
