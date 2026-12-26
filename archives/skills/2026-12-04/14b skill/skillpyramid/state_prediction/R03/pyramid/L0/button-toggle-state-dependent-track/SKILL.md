---
name: button-toggle-state-dependent-track
description: |
  Toggle a track connected to the inspection pair based on the pre-press relationship between the pair's stations.
---

# Button Toggle Based on Station Relationship

## Purpose
Toggle a track connected to the inspection pair (AB, CD, or BE) when a button (K1, K2, or K3) is pressed. The specific track toggled depends on the pre-press relationship (direct, indirect, disconnected) between the pair's stations.

## When to Use
When a button press (K1, K2, K3) is executed, and the inspection pair (AB, CD, BE) is assigned to that button. The toggle action is state-dependent and must be determined by the current connectivity between the pair's stations.

## Inputs / Expected Context
- The current track map state (presence/absence of tracks).
- The pre-press relationship classification (direct, indirect, disconnected) between the inspection pair's stations.

## Workflow
1. Identify the inspection pair assigned to the pressed button (e.g., K1 → AB, K2 → CD, K3 → BE).
2. Determine the pre-press relationship between the pair's stations (direct, indirect, disconnected).
3. Select the track to toggle based on the relationship:
   - If direct: Toggle the track between the pair (e.g., AB, CD, BE).
   - If indirect: Toggle a track connected to one of the pair's stations (e.g., AD, BC, DE).
   - If disconnected: Toggle a track that connects the pair (e.g., AB, CD, BE) or a related track (e.g., AC, AE).
4. Perform the toggle: Add the track if absent, remove it if present.

## Verification
- Confirm that the toggle action aligns with the pre-press relationship classification.
- Ensure the modified track is connected to the inspection pair's stations.
- Validate that the toggle action adheres to the problem's rule that "the same button and relationship always select the same edit."

## Constraints / Guardrails
- The track toggled must be connected to at least one station in the inspection pair.
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship.
- This skill does not handle edge cases where multiple tracks could be toggled (e.g., K3 toggling BC or DE when BE is disconnected).

## Output
A track modification (addition or removal) that depends on the pre-press relationship between the inspection pair's stations.
