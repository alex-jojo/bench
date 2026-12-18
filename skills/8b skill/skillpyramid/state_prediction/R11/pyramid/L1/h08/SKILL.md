---
name: state-prediction-r11-h08
description: |
  Determines button action outcomes by classifying pre-press relationships between inspection pairs using the track-relationship-classifier skill.
---

# Button Action and Relationship Classification with Reuse

## Purpose
Evaluates button actions by first classifying the pre-press relationship (direct/indirect/disconnected) between inspection pairs using the track-relationship-classifier skill. Applies toggle rules based on this classification to predict track changes.

## When to Use
- When predicting the effect of a single button press on track configurations.
- After obtaining the pre-press relationship classification for an inspection pair.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: pre-press relationship evaluation | provides: direct/indirect/disconnected classification] to determine the relationship between the inspection pair's stations.
2. **Apply Toggle Rules**:
   - **K1 (AB)**:
     - If **direct**, pressing K1 removes AB.
     - If **indirect** or **disconnected**, pressing K1 adds AB.
   - **K2 (CD)**:
     - If **direct**, pressing K2 removes CD.
     - If **indirect** or **disconnected**, pressing K2 adds CD.
   - **K3 (BE)**:
     - If **direct**, pressing K3 removes BE.
     - If **indirect** or **disconnected**, pressing K3 adds BE.

## Verification
- Confirm that the button action (add/remove) matches the relationship classification:
  - Direct → Remove inspection pair track.
  - Indirect/Disconnected → Add inspection pair track.
- Validate against observed trajectories (e.g., H08 steps 1-8).

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks.
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).
- Resolves conflicts by prioritizing inspection pair tracks unless explicitly overridden by observed anomalies.

## Output
- Predicted track configuration after one button press, based on pre-press relationship classification.
- Classification result ("direct", "indirect", "disconnected") for the inspection pair.
