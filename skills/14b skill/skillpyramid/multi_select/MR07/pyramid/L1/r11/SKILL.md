---
name: multi-select-mr07-r11
description: |
  Configure devices for training sessions with breakout groups using shared lighting setup
---

# Device Configuration for Training with Breakout Groups

## Purpose
Configure essential devices for training sessions requiring breakout groups, delegating foundational lighting setup to a shared capability.

## When to Use
When organizing a training session (training = true) that requires attendees to split into breakout groups (breakout_groups = true), with no conflicting attributes overriding device requirements.

## Inputs / Expected Context
- Training session confirmed (training = true)
- Breakout groups required (breakout_groups = true)
- No conflicting attributes (e.g., remote_attendees = false, large_meeting = false)
- Shared whiteboard link (f) and lectern amplification (e) available in catalog

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room configuration | provides: main lighting activation]
2. Enable device "e" (Lectern amplification) using enable_device("e")
3. Enable device "f" (Shared whiteboard link) using enable_device("f")
4. Confirm all required devices are enabled in the on-list before calling ready()

## Verification
- The on-list must contain "e" (Lectern amplification) and "f" (Shared whiteboard link)
- Main lighting (a) status is guaranteed by the reused skill's output
- No conflicting devices are enabled (c, d, x, y remain off)

## Constraints / Guardrails
- Only applies to training sessions with breakout groups (training = true, breakout_groups = true)
- Does not handle remote_attendees or large_meeting scenarios
- Cannot override or disable main lighting (a) once activated by the shared skill

## Output
- Devices "e" (Lectern amplification) and "f" (Shared whiteboard link) enabled
- Room readiness confirmed with foundational lighting setup guaranteed
