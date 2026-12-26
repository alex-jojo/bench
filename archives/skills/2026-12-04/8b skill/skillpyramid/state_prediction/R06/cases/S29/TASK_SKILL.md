# Track Classification Before K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the station pair AB as direct, indirect, or disconnected before pressing K1 based on the current track configuration.

## Possible Strategies
1. **Check Direct Track**: Verify if the direct track AB exists in the current map.
2. **Evaluate Indirect Connectivity**: If AB has no direct track, determine if stations A and B are connected through other tracks (e.g., AC-BC, AD-BD).
3. **Apply Toggle Rule**: Confirm K1 toggles AB, but classification occurs before the press.

## Retrieved Lessons
- **Track Toggle Rule**: K1 toggles AB (adds if absent, removes if present) per `state-prediction-r06-h12`.
- **Indirect Path Analysis**: Existing tracks AC, AD, BC, BD create indirect connections between A and B via C/D (from `track-toggle-and-connectivity-classification`).
- **Classification Priority**: Direct tracks override indirect paths in classification (from `track-toggle-and-connectivity-classification`).

## Execution Checklist
- **Current Tracks**: AC, AD, BC, BD, DE (from `initial_observation`).
- **Direct Track Check**: AB is absent → proceed to indirect analysis.
- **Indirect Path Verification**: 
  - A ↔ C ↔ B (AC + BC)
  - A ↔ D ↔ B (AD + BD)
  → Indirect connection confirmed.
- **Classification**: No direct track, but indirect path exists → **indirect**.

## Cautions
- The toggle effect (adding AB) occurs after classification.
- Indirect paths depend on the pre-press track state.
- No other tracks are modified by K1 (per `state-prediction-r06-h12`).

Current observations and environment feedback always override this skill.