---
name: state-prediction-r11-h11
description: |
  Manages track toggles and pre-press relationship classification by reusing standardized logic
---

## Purpose
Determines the pre-press relationship between inspection pairs and manages track state transitions using a standardized classifier.

## When to Use
- When predicting track state changes after a single button press.
- For evaluating connectivity states before applying track modifications.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).
- Button action (K1, K2, or K3) specifying the track to toggle.

## Workflow
1. **Identify Target Track**: Map the button action to its assigned track (K1→AB, K2→CD, K3→BE).
2. **Classify Pre-Press Relationship**:  
   - Use [reuse skill: track-relationship-classifier | when: pre-press relationship classification | provides: track relationship determination] to determine if the inspection pair is "direct", "indirect", or "disconnected".
3. **Apply Track Toggle**:  
   - If the button action is to add/remove the track, invert its presence in the map state.
4. **Post-Press Classification**:  
   - Reuse the same classifier to determine the new relationship after the track change.

## Verification
- Confirm the pre-press classification matches the map state before the toggle.
- Validate that the post-press classification reflects the updated track configuration.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks directly.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).

## Output
- Pre-press relationship classification ("direct", "indirect", "disconnected").
- Updated track state after applying the button press.
