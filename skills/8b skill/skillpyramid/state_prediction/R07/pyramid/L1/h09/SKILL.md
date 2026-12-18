---
name: state-prediction-r07-h09
description: |
  Skill: Button Press Effects Based on Inspection Pairs with Reuse
---

# Skill: Button Press Effects Based on Inspection Pairs

## Purpose
Provides the workflow to determine the effect of button presses on track maps using reusable inspection pair toggle logic.

## When to Use
When analyzing button press effects on track maps, particularly for trajectories involving inspection pair toggles.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current map state (track presence/absence)
- Button press action (e.g., K1, K2, K3)

## Workflow
1. Identify the inspection pair from the button press (e.g., "AB" for K1).
2. [reuse skill: toggle-inspection-pair-track | when: inspection pair is known | provides: toggles track between inspection pair stations]
3. Update the map state to reflect the toggled track.
4. Analyze the pre-press relationship between the inspection pair stations using the updated map state.

## Verification
- Confirm the track between the inspection pair stations is toggled (added/removed).
- Validate the pre-press relationship classification (direct, indirect, disconnected) based on the updated map state.

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.
- Preserves other tracks unchanged.
- Assumes inspection pair toggles are deterministic based on current map state.

## Output
The updated map state with the toggled track and pre-press relationship classification for the inspection pair.
