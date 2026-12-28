---
name: state-prediction-r08-h18
description: |
  Predicts and applies track edits based on the pre-press relationship determined by the relationship-analyzer skill.
---

# State Prediction for Track Edits

## Purpose
Predicts track modifications based on the pre-press relationship of inspection pairs using the relationship-analyzer skill.

## When to Use
When analyzing inspection pairs to determine track edits based on their pre-press relationship.

## Inputs / Expected Context
- Inspection pair (e.g., BE)
- Pre-press track map state

## Workflow
1. [reuse skill: relationship-analyzer | when: analyzing inspection pair BE | provides: pre-press relationship]
2. Based on the returned relationship:
   - If direct: [reuse skill: remove-direct-track | when: direct relationship | provides: remove track between stations]
   - If indirect: [reuse skill: adjust-indirect-track | when: indirect relationship | provides: remove or add track as needed]
   - If disconnected: [reuse skill: add-disconnected-track | when: disconnected relationship | provides: add track between stations]
3. Update the track map accordingly.

## Verification
Confirm the track is modified according to the pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to the specified inspection pair (BE) in this context.
- Assumes the relationship-analyzer provides accurate pre-press relationship classifications.
- Preserves other track modifications from other inspection pairs.

## Output
Updated track map with the applied edit based on the inspection pair's pre-press relationship.
