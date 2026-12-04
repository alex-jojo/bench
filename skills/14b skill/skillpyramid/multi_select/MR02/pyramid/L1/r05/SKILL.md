---
name: multi-select-mr02-r05
description: |
  Extend breakout-group setup with remote-attendee device requirements when both `remote_attendees` and `breakout_groups` are true.
---

# Remote Attendee Breakout Setup

## Purpose
Build on the core breakout-group rule by enabling additional devices (`d`, `e`, `f`) when `remote_attendees` is true, ensuring full remote collaboration support during group splits.

## When to Use
When both `breakout_groups`:true and `remote_attendees`:true are present in booking attributes.

## Inputs / Expected Context
- Observation of `breakout_groups`:true and `remote_attendees`:true
- Current device states from initial observation

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: core breakout group setup]
2. Verify `remote_attendees`:true in booking attributes
3. Turn on devices `d`, `e`, and `f` if not already on
4. Confirm final state with `ready()` call

## Verification
- Final on-list must be `["a", "b", "d", "e", "f"]`
- `ready()` call must succeed after all changes
- Device `c` must be off (as per R05 trajectory)

## Constraints / Guardrails
- Only applies when both `breakout_groups` and `remote_attendees` are true
- Requires explicit verification of `remote_attendees` after base breakout setup
- Conflicts with `large_meeting` attribute require separate validation

## Output
- Devices `a`, `b`, `d`, `e`, `f` are on
- All other devices are off
- Room is marked ready with successful `ready()` call
