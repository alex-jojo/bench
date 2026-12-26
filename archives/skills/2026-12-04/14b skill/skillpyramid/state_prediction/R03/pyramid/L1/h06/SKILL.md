---
name: state-prediction-r03-h06
description: |
  Provisional Skill using state-dependent track toggle mechanism
---

# Provisional Skill with Reused Track Toggle Logic

## Purpose
Provisional skill for predicting track map changes after button presses, delegating state-dependent toggle logic to a shared capability.

## When to Use
When executing button presses (K1, K2, K3) that affect tracks related to their assigned inspection pairs (AB, CD, BE). The toggle action depends on the pre-press relationship between the pair's stations.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks)
- Pre-press relationship classification (direct, indirect, disconnected) for the inspection pair

## Workflow
1. Identify the inspection pair assigned to the pressed button (K1 → AB, K2 → CD, K3 → BE)
2. Determine the pre-press relationship between the pair's stations
3. [reuse skill: button-toggle-state-dependent-track | when: button press with inspection pair | provides: track toggle based on relationship state]
4. Verify the toggle action aligns with the relationship classification and problem constraints

## Verification
- Confirm the reused skill's toggle action matches the pre-press relationship
- Ensure the modified track is connected to the inspection pair's stations
- Validate the toggle adheres to the "same button and relationship → same edit" rule

## Constraints / Guardrails
- Relies on the shared skill's logic for track selection
- Does not handle edge cases beyond the shared skill's scope
- Assumes accurate relationship classification as input

## Output
Track modification (addition/removal) determined by the shared state-dependent toggle mechanism
