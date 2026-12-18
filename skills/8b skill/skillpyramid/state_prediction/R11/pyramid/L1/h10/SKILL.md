---
name: state-prediction-r11-h10
description: |
  Predicts track state changes and pre-press relationships for button presses using standardized classification
---

# Button Press Effects and Relationship Classification

## Purpose
Predicts track state changes and pre-press relationships for button presses by leveraging standardized classification.

## When to Use
- When determining track state changes after a button press.
- When analyzing pre-press relationships for inspection pairs.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Identify Inspection Pair**: Determine the stations associated with the pressed button (e.g., K1 → AB).
2. **Classify Pre-Press Relationship**: Use [reuse skill: track-relationship-classifier | when: pre-press classification | provides: relationship type] to classify the relationship as direct, indirect, or disconnected.
3. **Apply Toggle**: Modify the track state based on the button’s inspection pair (e.g., K1 toggles AB).

## Verification
- Confirm classification matches the current map state.
- Validate that track state changes align with the button's toggle rule.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).

## Output
- Updated track state after toggle.
- Pre-press relationship classification (direct/indirect/disconnected) via reuse.
