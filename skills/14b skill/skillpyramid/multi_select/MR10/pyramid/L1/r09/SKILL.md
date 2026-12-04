---
name: multi-select-mr10-r09
description: |
  Provisional Skill for Room Setup (Instance R09) with Breakout Group Delegation
---

# Provisional Skill for Room Setup (Instance R09)

## Purpose
Configure room devices for scenarios requiring both presentation and large meeting setups, with breakout group delegation.

## When to Use
- When `presentation` is true and `large_meeting` is true.
- When `breakout_groups` is true (handled via reuse).

## Inputs / Expected Context
- Observation of `presentation: true`, `large_meeting: true`, and potentially `breakout_groups: true`.

## Workflow
1. Turn on device **a** if `presentation` is true and it is not already on.
2. Turn on device **c** if `large_meeting` is true and it is not already on.
3. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: ensures a and b are on]  
   *Execute this skill if `breakout_groups` is true to ensure devices **a** and **b** are on.*

## Verification
- Confirm that **a** is on if `presentation` is true.
- Confirm that **c** is on if `large_meeting` is true.
- Confirm that **a** and **b** are on if `breakout_groups` is true.

## Constraints / Guardrails
- This skill assumes `presentation` and `large_meeting` are true by design.
- Does not address deactivation of devices **d** or **x**; their behavior under `remote_attendees: false` remains unverified.

## Output
- Devices **a**, **b**, and **c** are on in the final state, satisfying presentation, large meeting, and breakout group requirements.
