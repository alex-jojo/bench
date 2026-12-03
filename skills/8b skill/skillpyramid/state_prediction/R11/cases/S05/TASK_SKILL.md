# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state after pressing a button and classifies the inspection pair's connectivity as direct, indirect, or disconnected.

## Possible Strategies
1. Identify the button press and its assigned station pair (K3 → BE)
2. Toggle the BE track based on current state (absent → add)
3. Analyze connectivity between B and E in the updated map

## Retrieved Lessons
- **track-relationship-classification**: Direct connections require a direct track; indirect connections use existing paths
- **state-prediction-r11-h08**: Only the inspection pair track is modified
- **state-prediction-r11-h18**: Connectivity analysis must account for all possible routes

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BC, CE, DE
- **Button Press**: K3 (BE)
- **Track Toggle**: Add BE (was absent)
- **Connectivity Check**:
  - Direct: BE track exists
  - Indirect: Path through C (BC + CE)
  - Disconnected: No path exists
- **Classification**: Indirect (BE track absent, but B-E connected via C)

## Cautions
- Assumes no unintended track modifications
- Connectivity analysis must consider all existing tracks
- Button press always toggles the same track for the same inspection pair

Current observations and environment feedback always override this skill.