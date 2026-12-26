# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, considering the toggle behavior of button actions on the inspection pair AB.

## Possible Strategies
Pressing K1 toggles the presence of the track between stations in its inspection pair (AB). Since AB is already present in the current map, this action removes it. The classification of the pair before pressing is determined by the current track state.

## Retrieved Lessons
- **state-prediction-r04-h19**: Button presses toggle the track between the two stations in the inspection pair. K1 (AB) toggles AB.
- **state-prediction-r04-h15**: Button actions are deterministic but may interact with other tracks, leading to unintended outcomes.
- **state-prediction-r04-h03**: The same button may have different effects based on the current state, but the toggle rule generally applies.

## Execution Checklist
1. **Check current state of track AB**: AB is present in the initial map.
2. **Toggle track AB**: Pressing K1 removes AB.
3. **Generate updated track map**: All original tracks remain except AB.

## Cautions
- The same button and relationship always select the same edit, ensuring consistent toggling.
- Current track state determines the outcome of the action. If AB were absent, pressing K1 would add it.
- Inconsistent trajectory data (e.g., step 2 adding CE) may indicate edge cases, but the toggle rule applies to the inspection pair as defined.

Current observations and environment feedback always override this skill.