---
name: multi-select-mr02-r14
description: |
  Provisional Skill for Room Setup (Instance R14) with breakout-group-device-control reuse
---

# Provisional Skill for Room Setup (Instance R14)

## Purpose
Handle room setup for breakout groups in large meetings, delegating core device control to the breakout-group-device-control skill and addressing additional context-specific requirements.

## When to Use
When booking attributes include `breakout_groups`:true and `large_meeting`:true.

## Inputs / Expected Context
- Observation of `breakout_groups`:true and `large_meeting`:true in booking attributes.
- Current device states from the initial observation.

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: core breakout group device setup]
2. Verify that `large_meeting` is true in the booking attributes.
3. If additional devices (e.g., `e`) are required for large meetings, enable them after the core breakout setup (this step may require further refinement based on episode data).
4. Confirm the final state using `ready()`.

## Verification
- Final on-list must include `["a", "b"]` from the shared part.
- Additional devices (e.g., `e`) must align with large-meeting-specific rules.
- The `ready()` call must succeed after all steps.

## Constraints / Guardrails
- Core breakout group setup is strictly delegated to `breakout-group-device-control`.
- Large-meeting-specific adjustments must not override the shared part's requirement to disable all non-`a`/`b` devices.
- Conflicts between `breakout_groups` and other attributes (e.g., `presentation`) are resolved by higher-level policies.

## Output
- Devices `a` and `b` are on (via shared part).
- Additional devices (e.g., `e`) are on if required by `large_meeting`.
- The room is marked as ready (`ready()` call succeeds).
