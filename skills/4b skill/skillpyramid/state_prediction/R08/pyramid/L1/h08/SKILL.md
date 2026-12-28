---
name: state-prediction-r08-h08
description: |
  Predicts track map changes using relationship-analyzer for consistent relationship-based edits
---

# State Prediction with Relationship Analyzer

## Purpose
Uses the relationship-analyzer skill to determine track edits based on inspection pair relationships

## When to Use
When analyzing inspection pairs (AB, CD, BE) to predict track map modifications

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Current track map state
- Button action (K1, K2, K3)

## Workflow
1. For each inspection pair:
   [reuse skill: relationship-analyzer | when: inspecting pair | provides: relationship analysis]
2. Determine pre-press relationship (direct/indirect/disconnected) for the pair
3. Apply track edit based on relationship:
   - Direct: Remove the track between stations
   - Indirect: Add the track if absent or remove if present
   - Disconnected: Add the track between stations
4. Update track map with the applied edit
5. Verify the track modification matches the relationship rule

## Verification
- Confirm the track is modified according to the determined relationship
- Ensure the edit follows the "same button and relationship always select same edit" rule
- Validate that track changes are consistent across all inspection pairs

## Constraints / Guardrails
- Only applies to direct relationships for track removal
- Preserves other track modifications from different inspection pairs
- Assumes the track exists in the pre-press state for direct relationships
- Handles untested possibilities by delegating to relationship-analyzer

## Output
Updated track map with applied edits based on inspection pair relationships
