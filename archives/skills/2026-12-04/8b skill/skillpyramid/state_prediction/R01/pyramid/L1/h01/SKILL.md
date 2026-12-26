---
name: state-prediction-r01-h01
description: |
  Predicts the relationship classification between CD stations before K2 press using track toggle logic.
---

# State Prediction for K2 Button

## Purpose
Predicts the relationship classification between stations in the inspection pair before toggling the track, using established toggle logic.

## When to Use
- When analyzing the effect of pressing K2 on the CD track.
- When determining the pre-press relationship state of the inspection pair.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks).
- Inspection pair assignment for K2 (CD).

## Workflow
1. [reuse skill: track-toggle-classification | when: assessing CD track state | provides: relationship classification]
2. Use the classification result to determine the pre-press relationship state.

## Verification
- Confirm the classification matches the map state before the toggle.
- Validate the prediction aligns with the expected toggle effect.

## Constraints / Guardrails
- Relies on the track-toggle-classification skill for classification logic.
- Assumes consistent button-to-edit mapping as per inspection_pairs.
- Does not handle indirect path calculations beyond the classified state.

## Output
- Classification of CD relationship (direct, indirect, disconnected) before the K2 press.
- Implied track presence/absence state based on classification.
