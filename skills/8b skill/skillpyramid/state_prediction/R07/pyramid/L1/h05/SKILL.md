---
name: state-prediction-r07-h05
description: |
  Classifies pre-press relationships using the toggle-inspection-pair-track skill for deterministic track modifications
---

# Button Effect and Relationship Classification

## Purpose
Classifies the pre-press relationship (direct, indirect, disconnected) between inspection pair stations before applying a track toggle. Integrates with the atomic toggle operation for consistent map state updates.

## When to Use
When analyzing the relationship state of an inspection pair (AB, CD, BE) before a button press. Triggers when determining the effect of pressing K1, K2, or K3.

## Inputs / Expected Context
- Current map state (track presence/absence)
- Inspection pair (AB, CD, or BE) associated with the pressed button
- Button identifier (K1, K2, or K3)

## Workflow
1. Identify the inspection pair based on the pressed button (K1→AB, K2→CD, K3→BE).
2. Analyze the current map state to determine the pre-press relationship:
   - **Direct**: Track exists between the stations
   - **Indirect**: Stations are connected via other tracks
   - **Disconnected**: No route exists between stations
3. [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle]
   - Toggles the track between the inspection pair stations
   - Maintains all other tracks unchanged
4. Return the pre-press relationship classification for use in trajectory analysis or state tracking.

## Verification
- Confirm the pre-press relationship matches the actual map state before any modifications
- Validate that only the inspection pair's track is toggled, preserving other tracks
- Ensure classification aligns with the inspection pair's connectivity state

## Constraints / Guardrails
- Only processes inspection pairs AB, CD, and BE
- Does not alter track states outside the inspection pair
- Requires a valid map state input for accurate classification

## Output
- Pre-press relationship classification (direct/indirect/disconnected)
- Updated map state with the toggled inspection pair track
