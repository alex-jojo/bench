---
name: state-prediction-r08-h17
description: |
  Predicts track edits for inspection pairs based on pre-press relationships.
---

# State Prediction for Track Edits

## Purpose
Determines track edits for inspection pairs by analyzing their pre-press relationships.

## When to Use
When evaluating track modifications for specific inspection pairs before a button press.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state

## Workflow
1. [reuse skill: relationship-analyzer | when: inspection pair | provides: determine relationship and apply edit]
2. Update the track map with the applied edit based on the inspection pair's pre-press relationship.

## Verification
Confirm the track map reflects the correct edit according to the inspection pair's pre-press relationship.

## Constraints / Guardrails
- Delegates relationship analysis and edit application to the relationship-analyzer skill.
- Preserves other track modifications from different inspection pairs.
- Assumes the relationship-analyzer provides accurate relationship classification and edit rules.

## Output
Updated track map with the applied edit for the inspection pair based on its pre-press relationship.
