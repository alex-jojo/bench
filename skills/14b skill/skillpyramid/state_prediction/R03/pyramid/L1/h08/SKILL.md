---
name: state-prediction-r03-h08
description: |
  Provisional Skill for Instance H08 using state-based track toggle logic
---

# Provisional Skill for Instance H08

## Purpose
Predict track modifications after a button press (K1, K2, K3) by delegating to a state-dependent toggle mechanism. The specific track modified depends on the pre-press relationship between the inspection pair's stations.

## When to Use
When executing a button press (K1, K2, K3) in a track map scenario where the inspection pair (AB, CD, BE) is assigned to the button. The toggle action depends on the connectivity state between the pair's stations.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks)
- Pre-press relationship classification (direct, indirect, disconnected) for the inspection pair
- Button press action (K1, K2, K3)

## Workflow
1. Identify the inspection pair assigned to the pressed button (K1 → AB, K2 → CD, K3 → BE).
2. Determine the pre-press relationship between the pair's stations (direct, indirect, disconnected).
3. [reuse skill: button-toggle-state-dependent-track | when: button press with inspection pair | provides: state-dependent track toggle]
4. Apply the result of the reuse reference to modify the track map (add/remove the determined track).

## Verification
- Confirm that the toggle action aligns with the pre-press relationship classification.
- Ensure the modified track is connected to the inspection pair's stations.
- Validate that the same button and relationship consistently select the same edit.

## Constraints / Guardrails
- The track toggled must be connected to at least one station in the inspection pair.
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship.
- This skill relies on the shared mechanism for state-based track editing, which handles edge cases where multiple tracks could be toggled.

## Output
A track modification (addition or removal) determined by the state-dependent toggle logic in `button-toggle-state-dependent-track`.
