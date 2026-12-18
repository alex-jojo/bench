# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing inspection pairs and applying toggle rules for K1, K2, K3.

## Possible Strategies
1. Identify the inspection pair for the button (K3 → BE).
2. Determine the pre-press relationship type (direct/indirect/disconnected) for BE.
3. Apply the button's toggle rule to the current map.
4. Predict the resulting track configuration.

## Retrieved Lessons
- **K3 (BE)** toggles the BE track: 
  - If present (direct), remove it.
  - If absent (disconnected), add it.
- **Pre-press relationship classification**: 
  - Direct: Track exists (BE is present in initial state).
  - Indirect: Connected via other tracks (not applicable here).
  - Disconnected: No route exists (not applicable here).

## Execution Checklist
- **Current Tracks**: AB, AD, AE, BC, BD, BE, CD.
- **Button Press**: K3 (BE).
- **Pre-Press Relationship**: Direct (BE is present).
- **Edit Rule**: Remove BE (since it is present).
- **Post-Press Tracks**: AB, AD, AE, BC, BD, CD.

## Cautions
- The same action may have different effects based on pre-press state; verify track existence before applying edits.
- Ensure no other tracks are modified unless explicitly stated by the rule.

Current observations and environment feedback always override this skill.