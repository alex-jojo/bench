---
name: state-prediction-r11-h12
description: |
  Determines the pre-press relationship between stations C and D using the track-relationship-classifier, then toggles the CD track based on that evaluation.
---

# Skill: Button K2 Toggles CD Track

## Purpose
Determines the pre-press relationship between stations C and D using the track-relationship-classifier, then toggles the CD track based on that evaluation.

## When to Use
- When assessing the pre-press state of button K2 (CD) in a track configuration.
- Before executing a track toggle operation for K2 to ensure correct state transitions.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair "CD" for relationship classification.
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: pre-press state evaluation | provides: direct/indirect/disconnected classification] to determine the relationship between C and D.
2. **Execute Toggle**: Toggle the presence of the CD track based on the classification result:
   - If classified as "direct" → remove CD.
   - If classified as "indirect" or "disconnected" → add CD.

## Verification
- Confirm the relationship classification matches the current map state.
- Validate that the CD track's presence/absence aligns with the classification result after toggling.

## Constraints / Guardrails
- Only operates on the CD track (K2 button).
- Requires accurate track configuration input for correct classification.
- Assumes undirected tracks (CD = DC).

## Output
- Updated track configuration with CD toggled based on pre-press relationship classification.
