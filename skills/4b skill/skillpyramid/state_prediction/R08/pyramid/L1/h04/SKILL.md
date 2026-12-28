---
name: state-prediction-r08-h04
description: |
  Predicts track map changes for button K3 (BE) by analyzing pre-press relationships and applying corresponding track edits using relationship-analyzer.
---

# State Prediction R08 H04

## Purpose
Predicts track map changes for button K3 (BE) by analyzing pre-press relationships and applying corresponding track edits.

## When to Use
When the inspection pair is BE and the pre-press relationship needs evaluation for track modifications.

## Inputs / Expected Context
- Inspection pair (BE)
- Pre-press track map state

## Workflow
1. Check the pre-press track map state for the inspection pair BE.
2. [reuse skill: relationship-analyzer | when: BE inspection pair | provides: relationship and edit action]
3. Apply the edit action determined by the relationship to update the track map.

## Verification
Confirm the track BE is modified according to the pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to BE inspection pair and valid pre-press states.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Updated track map with the applied edit based on the inspection pair's pre-press relationship.
