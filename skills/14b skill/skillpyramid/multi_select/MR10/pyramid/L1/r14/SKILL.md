---
name: multi-select-mr10-r14
description: |
  Device Configuration for Large Meetings with Breakouts (with video conferencing reuse)
---

# Device Configuration for Large Meetings with Breakouts

## Purpose
Provide device configuration rules for large meetings with breakouts, delegating video conferencing setup to a shared atomic capability.

## When to Use
Triggered when `large_meeting = true`, regardless of other attributes like `presentation` or `breakout_groups`.

## Inputs / Expected Context
- Observation of `large_meeting` attribute set to true
- No conflicting attributes (e.g., `training`, `presentation`, `breakout_groups`)

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")` when `large_meeting = true` (observed in R14, rewarded upon enable).
2. Enable device `b` (Door occupancy sign) using `enable_device("b")` when `large_meeting = true` (observed in R14, rewarded upon enable).
3. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: enable device d]

## Verification
- Confirm devices `a` and `b` appear in the final on-list when `large_meeting = true`
- Ensure device `d` is only enabled when `remote_attendees = true` (via reuse reference)
- Verify no extraneous devices (`x`, `y`, `e`, `f`) are enabled

## Constraints / Guardrails
- Only applicable when `large_meeting = true`
- Device `d` is conditionally enabled via reuse reference (not directly in this skill)
- Must not enable `x`, `y`, `e`, or `f` for this scenario

## Output
Devices `a` and `b` enabled for large meetings, with video conferencing terminal (d) enabled conditionally via reuse reference when remote_attendees is true
