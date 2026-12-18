---
name: lectern-amplification-for-training
description: |
  Provides audio support for training sessions using the lectern amplification device with foundational lighting
---

# Lectern Amplification for Training

## Purpose
Delivers audio amplification specifically for training sessions to ensure clear communication, built on foundational lighting.

## When to Use
When `training = true` to enable the lectern amplification device for audio support.

## Inputs / Expected Context
- `training` attribute set to true indicating a training session is required.
- Implicit dependency on `main-lighting` for basic room illumination.

## Workflow
[reuse skill: main-lighting | when: lighting activation | provides: basic illumination]
[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]
Enable device `e` (Lectern amplification) to ensure audio clarity during training sessions.

## Verification
Confirm device `a` (Main lighting) and `e` (Lectern amplification) are present in the on-list when `training = true`.

## Constraints / Guardrails
- Only activates when `training = true`; irrelevant for meetings without training.
- Device `e` is mandatory for all training sessions regardless of other attributes (presentation, breakout groups, remote attendees).
- Cannot be omitted if training is true.
- Relies on `main-lighting` being pre-enabled as a foundational requirement.

## Output
Audio amplification device (e) enabled for training sessions, with foundational lighting (a) ensured through dependency.
