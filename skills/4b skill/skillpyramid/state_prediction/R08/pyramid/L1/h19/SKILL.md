---
name: state-prediction-r08-h19
description: |
  Applies track edits to inspection pairs based on their pre-press relationship status using the relationship-analyzer skill.
---

# State Prediction Skill

## Purpose
Applies track edits to inspection pairs based on their pre-press relationship status using the relationship-analyzer skill.

## When to Use
When analyzing track maps for inspection pairs (AB, CD, BE) and determining appropriate track modifications.

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Current track map state
- Button press action

## Workflow
1. For each inspection pair:
   - [reuse skill: relationship-analyzer | when: inspection pair | provides: relationship status]
   - Based on the returned relationship (direct/indirect/disconnected):
     - Direct: Remove the track between the stations
     - Indirect: Remove the track if it exists; add it if it doesn't
     - Disconnected: Add the track between the stations
2. Apply the determined track edit to the map
3. Verify the edit aligns with the relationship type and track map state

## Verification
Confirm the track is modified according to the pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to direct relationships for track removal
- Assumes the track exists in the pre-press state for direct relationships
- Preserves other track modifications from other inspection pairs

## Output
Updated track map with the applied edit based on the inspection pair's pre-press relationship
