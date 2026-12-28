---
name: state-prediction-r08-h20
description: |
  Predicts track map changes after a button press by applying rules for direct/indirect/disconnected relationships.
---

# State Prediction for Button Press

## Purpose
Predicts track map modifications based on inspection pair relationships before a button press.

## When to Use
When analyzing the pre-press track map for inspection pairs (e.g., AB, CD, BE) and determining the effect of a button press.

## Inputs / Expected Context
- Inspection pair (e.g., K1: AB, K2: CD, K3: BE)
- Pre-press track map state
- Button press action (e.g., K1, K2, K3)

## Workflow
1. For each inspection pair:
   a. [reuse skill: relationship-analyzer | when: inspection pair | provides: determine relationship and apply edit]
2. Update the track map accordingly based on the button press action.

## Verification
Confirm that tracks are added or removed as per the inspection pair's pre-press relationship and button action.

## Constraints / Guardrails
- Only applies to direct relationships; does not affect indirect or disconnected pairs.
- Assumes the track exists in the pre-press state for direct relationships.
- Prioritizes consistency with the RELATION ANALYZER's assignment for K3 (BE).

## Output
Updated track map after applying the button press action based on the inspection pair's pre-press relationship.
