---
name: state-prediction-r04-h08
description: |
  Skill: Button Press Effects on Track Toggles with Inspection Pair Logic
---

# Button Press Effects on Track Toggles with Inspection Pair Logic

## Purpose
Execute button press actions (K1, K2, K3) that toggle tracks between assigned inspection pairs (AB, CD, BE) using a reusable inspection pair toggle mechanism.

## When to Use
When processing button presses (K1, K2, K3) in scenarios where the inspection pair's pre-press relationship (direct/indirect/disconnected) determines the toggle behavior.

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Inspection pair assigned to the button (AB for K1, CD for K2, BE for K3)
- Pre-press relationship classification of the inspection pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press executed | provides: toggle track between inspection pair based on pre-press relationship]
2. Record the resulting track state after the toggle operation

## Verification
Confirm the track between the inspection pair is toggled (present if absent, absent if present) according to the pre-press relationship state.

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., adding unrelated tracks like CE/DE observed in step 2)
- Assumes inspection pair relationship classification is accurate
- K3 (BE) effects remain untested in this trajectory
- Anomalies like K1 adding CE in step 2 are not reproducible under this rule

## Output
Track between inspection pair is toggled based on pre-press relationship state
