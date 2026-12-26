---
name: multi-select-mr07-r05
description: |
  Provisional Skill for Instance R05 with lighting reuse
---

# Provisional Skill for Instance R05

## Purpose
Provisional configuration for scenarios with training, remote attendees, and large meetings, delegating foundational lighting setup to shared capability

## When to Use
When handling scenarios with `training=true`, `remote_attendees=true`, and `large_meeting=true`, after ensuring room readiness through shared lighting activation

## Inputs / Expected Context
- Room readiness confirmed via [reuse skill: enable-main-lighting-on-room-ready | when: room preparation | provides: main lighting activation]
- Meeting attributes: `training=true`, `remote_attendees=true`, `large_meeting=true`
- Device catalog available with standard IDs

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room preparation | provides: main lighting activation]
2. Enable device d (Video conferencing terminal) for remote attendees
3. Enable device e (Lectern amplification) for training session
4. Enable device b (Door occupancy sign) for large meeting
5. Confirm all required devices are enabled before calling ready()

## Verification
- On-list contains "a" (Main lighting) from shared capability
- Devices d, e, b are enabled as per meeting attributes
- Final on-list matches expected configuration for R05 scenario

## Constraints / Guardrails
- Requires shared lighting capability to be executed first
- Cannot override lighting configuration once shared skill is applied
- Only applicable for scenarios with specified meeting attributes

## Output
- Complete device configuration for R05 scenario with verified readiness
- All required devices enabled in proper sequence with shared lighting foundation
