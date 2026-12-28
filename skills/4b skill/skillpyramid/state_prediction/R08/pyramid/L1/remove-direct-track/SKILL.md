---
name: remove-direct-track
description: |
  Removes a track between two stations if they are directly connected before the press, leveraging the relationship-analyzer for relationship determination.
---

# Remove Direct Track

## Purpose
Removes a track between two stations if they are directly connected before the press, using the relationship-analyzer to determine the pre-press relationship.

## When to Use
When the inspection pair's pre-press relationship is direct (track present and no indirect path).

## Inputs / Expected Context
- Inspection pair (e.g., BE)
- Pre-press track map state

## Workflow
1. [reuse skill: relationship-analyzer | when: inspection pair and track map | provides: relationship and edit rule]
2. If the relationship is direct:
   a. Remove the track between the two stations.
3. Update the track map accordingly.

## Verification
Confirm the track is removed if the pre-press relationship was direct.

## Constraints / Guardrails
- Only applies to direct relationships; does not affect indirect or disconnected pairs.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Track removed between the inspection pair's stations if the relationship was direct.
