---
name: state-prediction-r03-h05
description: |
  Provisional Skill for Instance H05 with state-based track toggle delegation
---

# Provisional Skill for Instance H05

## Purpose
Predict track modifications from button presses (K1, K2, K3) by delegating to a state-dependent toggle mechanism for inspection pairs (AB, CD, BE).

## When to Use
When executing button presses (K1, K2, K3) in the context of the H05 trajectory, where track modifications depend on the pre-press relationship (direct/indirect/disconnected) between the inspection pair's stations.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks)
- Pre-press relationship classification (direct, indirect, disconnected) between the inspection pair's stations
- Button press action (K1, K2, K3)

## Workflow
1. Identify the inspection pair assigned to the pressed button (K1 → AB, K2 → CD, K3 → BE).
2. Determine the pre-press relationship between the pair's stations (direct, indirect, disconnected).
3. [reuse skill: button-toggle-state-dependent-track | when: button press with inspection pair relationship | provides: track toggle based on station connectivity]
4. Record the resulting track modification (addition or removal) as observed in H05 trajectory steps.

## Verification
- Confirm the inspection pair and relationship classification match the button press context
- Validate that the track modification aligns with the H05 trajectory observations
- Ensure the toggle action adheres to the problem's rule that "the same button and relationship always select the same edit"

## Constraints / Guardrails
- Limited to the H05 trajectory's observed behavior
- Does not handle edge cases outside the tested states (e.g., K1 with direct A-B connection)
- Relationship classification must be accurate for proper toggle execution

## Output
A track modification (addition or removal) consistent with the H05 trajectory's observed behavior for the given button press and station relationship.
