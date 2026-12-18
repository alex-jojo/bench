---
name: state-prediction-r11-h14
description: |
  Toggles tracks based on inspection pairs using pre-press relationship classification
---

# Track Toggle via Inspection Pairs

## Purpose
Toggles tracks corresponding to inspection pairs while leveraging pre-press relationship classification to determine initial state.

## When to Use
- When executing button presses that toggle tracks via inspection pairs.
- [reuse skill: track-relationship-classifier | when: inspecting station pairs | provides: direct/indirect/disconnected classification] to determine pre-press relationships.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier] to determine the pre-press relationship between the inspection pair's stations.
2. **Execute Toggle**: Toggle the track corresponding to the inspection pair (K1=AB, K2=CD, K3=BE).
3. **Update State**: Modify the map state based on the toggle operation.

## Verification
- Confirm the toggle operation matches the inspection pair's track.
- Validate the relationship classification aligns with the pre-press map state.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks during classification.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).

## Output
- Updated map state after track toggle.
- Classified pre-press relationship (direct/indirect/disconnected) for audit.
