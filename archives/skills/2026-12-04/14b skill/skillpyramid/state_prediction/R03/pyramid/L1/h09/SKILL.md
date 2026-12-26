---
name: state-prediction-r03-h09
description: |
  Provisional Skill for Instance H09 with state-dependent track toggle delegation
---

# Provisional Skill for Instance H09

## Purpose
Predict track map changes after button presses by delegating to a shared state-dependent toggle mechanism.

## When to Use
When executing button presses (K1, K2, K3) in a track map scenario where the inspection pair's relationship (direct/indirect/disconnected) determines the toggle action.

## Inputs / Expected Context
- Current track map state
- Pre-press relationship classification for the inspection pair (AB, CD, BE)
- Button press action (K1, K2, K3)

## Workflow
1. Identify the inspection pair assigned to the pressed button (K1→AB, K2→CD, K3→BE)
2. [reuse skill: button-toggle-state-dependent-track | when: button press occurs | provides: state-dependent track toggle]
3. Apply the toggle result from the reused skill to update the track map

## Verification
- Confirm the reused skill's toggle action aligns with the pre-press relationship classification
- Validate that the modified track is connected to the inspection pair's stations
- Ensure the toggle action adheres to the rule that "the same button and relationship always select the same edit"

## Constraints / Guardrails
- Relies on accurate relationship classification (direct/indirect/disconnected) for the inspection pair
- Does not handle edge cases where multiple tracks could be toggled (e.g., K3 toggling BC or DE when BE is disconnected)

## Output
A track modification (addition or removal) determined by the state-dependent toggle mechanism, consistent with the inspection pair's pre-press relationship.
