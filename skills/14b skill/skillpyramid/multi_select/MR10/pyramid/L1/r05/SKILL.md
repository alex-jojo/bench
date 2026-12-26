---
name: multi-select-mr10-r05
description: |
  Provisional Skill for Instance R05 with Reuse Reference
---

# Provisional Skill for Instance R05

## Purpose
Provide device configuration for breakout groups with conditional video conferencing based on remote attendance status

## When to Use
Triggered when breakout_groups = true and remote_attendees status needs evaluation

## Inputs / Expected Context
- Observation of `breakout_groups` attribute set to true
- Evaluation of `remote_attendees` attribute
- No conflicting attributes (e.g., `training`, `presentation`)

## Workflow
1. Enable device `b` (Door occupancy sign) using `enable_device("b")`
2. Enable device `a` (Main lighting) using `enable_device("a")`
3. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: enables device d for remote sessions]
4. If `breakout_groups` is true, ensure device `f` (Shared whiteboard link) is enabled

## Verification
- Confirm devices `b`, `a`, and optionally `d`/`f` appear in the final on-list
- Ensure device `d` is only enabled when `remote_attendees = true` (managed by reuse skill)
- Verify device `f` is enabled when `breakout_groups = true`

## Constraints / Guardrails
- Only applicable when `breakout_groups = true`
- Device `d` conditionality is delegated to reuse skill
- Device `f` must be explicitly enabled for breakout groups

## Output
Room configuration with door occupancy sign, main lighting, and conditional video conferencing terminal (d) and shared whiteboard link (f) based on attribute values
