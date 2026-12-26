---
name: multi-select-mr07-r14
description: |
  Provisional Skill for Instance R14 with lighting delegation
---

# Provisional Skill for Instance R14

## Purpose
Provisional configuration for meetings with large groups and remote attendees, delegating foundational lighting setup to a shared capability.

## When to Use
For meetings where `large_meeting = true` and `remote_attendees = true`, requiring door occupancy sign (b) and video conferencing terminal (d), with foundational lighting handled separately.

## Inputs / Expected Context
- `large_meeting = true` (room capacity indicator required)
- `remote_attendees = true` (remote participation required)
- Main lighting (a) is available in the catalog

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room is ready | provides: main lighting enabled]
2. Enable device "b" (Door occupancy sign) when `large_meeting = true`
3. Enable device "d" (Video conferencing terminal) when `remote_attendees = true`
4. Confirm the on-list contains ["a", "b", "d"] before calling ready()

## Verification
- The on-list must contain "a", "b", and "d" before calling ready()
- Device status confirms "a" is enabled via reuse
- No extraneous devices like "e" should be enabled

## Constraints / Guardrails
- Do not enable "e" (Lectern amplification) unless explicitly required by additional attributes
- Avoid enabling "f" (Shared whiteboard link) without explicit request
- Lighting setup is delegated to the shared capability and cannot be modified here

## Output
- Room readiness confirmed with ["a", "b", "d"] enabled
- No unneeded devices enabled
- Task success confirmed by final on-list matching required devices
