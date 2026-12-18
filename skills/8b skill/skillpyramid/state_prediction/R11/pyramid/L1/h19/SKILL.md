---
name: state-prediction-r11-h19
description: |
  Toggles the CD track based on pre-press relationship classification using the track-relationship-classifier.
---

# Track State Prediction (H19)

## Purpose
Toggles the CD track based on pre-press relationship classification to achieve a specific post-press state.

## When to Use
- When predicting track changes for inspection pair CD (K2 button).
- After determining the pre-press relationship via the track-relationship-classifier.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair "CD".
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: "classify CD relationship" | provides: "direct/indirect/disconnected classification"] to determine the pre-press relationship.
2. **Evaluate Edit Logic**:
   - *Direct*: CD is present → remove CD (toggle).
   - *Indirect* or *Disconnected*: CD is absent → add CD (toggle).
3. **Apply Edit**: Press K2 to toggle CD track state.

## Verification
- Confirm CD track state matches the toggle logic based on pre-press classification.
- Validate that indirect/disconnected states trigger CD addition, while direct states trigger removal.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks.
- Assumes undirected tracks (CD = DC).
- Relies on accurate pre-press classification from track-relationship-classifier.

## Output
- Updated track configuration with CD toggled based on pre-press relationship classification.
