---
name: state-prediction-r04-h17
description: |
  Skill: Button Press Effects Based on Pair Relationship (using track toggle)
---

# Button Press Effects Based on Pair Relationship

## Purpose
Execute button press actions by toggling the track between assigned inspection pairs (AB, CD, BE) based on their pre-press relationship state.

## When to Use
When processing button presses (K1, K2, or K3) and needing to modify tracks between inspection pairs according to their connection status.

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Pre-press relationship classification of the assigned pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: evaluating button press effects | provides: track toggle based on pair relationship]
2. Confirm the track modification aligns with the pre-press relationship state (direct → removed, indirect/disconnected → added)

## Verification
Validate that the track between the inspection pair is toggled correctly based on its pre-press relationship classification.

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., CE/DE additions)
- Assumes accurate relationship classification
- Unresolved cases (e.g., K2 indirect removal in trajectory H17 step 3) remain untested

## Output
Track between inspection pair is toggled according to pre-press relationship state
