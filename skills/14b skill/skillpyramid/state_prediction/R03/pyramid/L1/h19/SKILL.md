---
name: state-prediction-r03-h19
description: |
  Skill for Instance H19
---

### Skill for Instance H19

**Observed Rules:**
- **K3 (BE):** Toggles a track related to the BE pair based on the pre-press relationship between B and E. For example, it may toggle BE (direct), BC (indirect), or a connecting track (disconnected).
- **K1 (AB):** Toggles a track related to the AB pair based on the pre-press relationship between A and B. This may involve AB (direct), AD/AC (indirect), or a connecting track (disconnected).
- **K2 (CD):** Toggles a track related to the CD pair based on the pre-press relationship between C and D. This may involve CD (direct), AE (indirect), or a connecting track (disconnected).

**Unresolved Cases:**
- The specific tracks toggled depend on the pre-press relationship (direct/indirect/disconnected) between the inspection pair's stations. This behavior is governed by the `button-toggle-state-dependent-track` skill, which encapsulates the state-dependent toggle logic.

**Supported Rule:**
- Pressing a button toggles a track connected to its assigned inspection pair (AB, CD, BE) based on the pre-press relationship between the pair's stations. The exact track modified is determined by the `button-toggle-state-dependent-track` skill, which handles state-dependent logic.

**Caveats:**
- The behavior of button presses (e.g., K3 toggling BC instead of BE) is consistent with the state-dependent toggle logic described in `button-toggle-state-dependent-track`. This skill delegates to the shared mechanism for determining the correct track to toggle.

# Button Toggle Based on Station Relationship (Instance H19)

## Purpose
Predict the track modification resulting from a button press (K1, K2, K3) in instance H19, using the state-dependent toggle logic encapsulated in `button-toggle-state-dependent-track`.

## When to Use
When a button press (K1, K2, K3) is executed in instance H19, and the inspection pair (AB, CD, BE) is assigned to that button. The toggle action depends on the pre-press relationship between the pair's stations.

## Inputs / Expected Context
- The current track map state (presence/absence of tracks).
- The pre-press relationship classification (direct, indirect, disconnected) between the inspection pair's stations.

## Workflow
1. Identify the inspection pair assigned to the pressed button (e.g., K1 → AB, K2 → CD, K3 → BE).
2. Determine the pre-press relationship between the pair's stations (direct, indirect, disconnected).
3. [reuse skill: button-toggle-state-dependent-track | when: button press and relationship classification | provides: track toggle based on relationship]
4. Perform the toggle: Add the track if absent, remove it if present, following the logic defined in `button-toggle-state-dependent-track`.

## Verification
- Confirm that the toggle action aligns with the pre-press relationship classification and the logic in `button-toggle-state-dependent-track`.
- Ensure the modified track is connected to the inspection pair's stations.
- Validate that the toggle action adheres to the problem's rule that "the same button and relationship always select the same edit."

## Constraints / Guardrails
- The track toggled must be connected to at least one station in the inspection pair.
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship.
- This skill relies on `button-toggle-state-dependent-track` to handle edge cases where multiple tracks could be toggled.

## Output
A track modification (addition or removal) that depends on the pre-press relationship between the inspection pair's stations, as determined by `button-toggle-state-dependent-track`.
