---
name: device-enablement-training-presentation
description: |
  Enables devices for training sessions with presentation, reusing foundational room setup
---

# Device Enablement for Training Sessions with Presentation

## Purpose
Configures room devices for training sessions that include presentations, building on foundational lighting and occupancy setup.

## When to Use
- For training sessions (training = true) with presentations (presentation = true)
- When enabling devices after foundational room setup

## Inputs / Expected Context
- Room booking request with training = true and presentation = true
- Precondition: main-lighting-and-door-sign skill has been executed

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: training session | provides: basic room setup]
2. Enable Lectern Amplification (e) for audio support
3. Enable Projector (c) for visual presentation
4. Enable Video Conferencing Terminal (d) for potential remote integration
5. Confirm readiness with final check

## Verification
- Main lighting (a) and Door occupancy sign (b) from shared setup are enabled
- Lectern Amplification (e), Projector (c), and Video Conferencing Terminal (d) are enabled
- No conflicting device states detected

## Constraints / Guardrails
- Requires successful completion of main-lighting-and-door-sign first
- Must be used only for training sessions with presentations
- Video Conferencing Terminal (d) inclusion is untested for remote_attendees = false
- Cannot omit foundational setup devices (a, b)

## Output
Confirmed device configuration for training presentation with foundational room setup
