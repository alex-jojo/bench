---
name: relationship-analyzer
description: |
  Determines the pre-press relationship (direct/indirect/disconnected) for an inspection pair and applies the corresponding track edit rule.
---

# Relationship Analyzer

## Purpose
Identifies the pre-press relationship for an inspection pair and applies the appropriate track edit based on that relationship.

## When to Use
When analyzing an inspection pair to determine the track edit based on its pre-press relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state

## Workflow
1. Check the pre-press relationship for the inspection pair:
   - Direct: Track is present and no indirect path exists.
   - Indirect: Track is absent but stations are connected via other stations.
   - Disconnected: No route connects the stations.
2. Apply the edit rule based on the relationship:
   - Direct: Remove the track between the stations.
   - Indirect: Remove the track if it exists; add it if it doesn't.
   - Disconnected: Add the track between the stations.
3. Update the track map accordingly.

## Verification
Confirm the track is modified according to the pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to direct relationships for track removal.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Updated track map with the applied edit based on the inspection pair's pre-press relationship.
