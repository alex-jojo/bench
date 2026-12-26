---
name: multi-select-mr10-r11
description: |
  Provisional Skill for Instance R11 with Reuse Reference
---

# Provisional Skill for Instance R11

## Purpose
Provisional configuration for room readiness with conditional device activation based on booking attributes.

## When to Use
Triggered for bookings with remote attendees (remote_attendees=true), presentations (presentation=true), and standard room readiness requirements.

## Inputs / Expected Context
- `remote_attendees = true` (requires video conferencing terminal)
- `presentation = true` (requires projector)
- General room readiness policies (door occupancy sign and main lighting)

## Workflow
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees=true | provides: device d enabled]
2. Enable `c` (Projector) when `presentation = true` using `enable_device("c")`
3. Enable `b` (Door occupancy sign) and `a` (Main lighting) as part of standard room readiness policies

## Verification
- Confirm device `d` is enabled via reuse reference
- Verify `c`, `b`, and `a` appear in final on-list
- Ensure no extraneous devices are enabled

## Constraints / Guardrails
- Only applies when `remote_attendees = true`
- Requires explicit `presentation = true` for projector activation
- Door occupancy sign (b) and main lighting (a) may be part of general readiness policies not explicitly tied to attributes

## Output
Room configuration with devices d (video conferencing), c (projector), b (door occupancy), and a (main lighting) enabled according to booking attributes
