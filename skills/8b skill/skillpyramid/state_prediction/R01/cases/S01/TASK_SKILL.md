# Predict Track State Before Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the relationship classification between stations in the inspection pair (CD) before toggling the track, using established toggle logic.

## Possible Strategies
1. Verify current track existence between inspection pair (CD)
2. Determine button press effect (add/remove track)
3. Predict post-press track configuration

## Retrieved Lessons
- **state-prediction-r01-h03** confirms that when CD is present in the initial state, stations C and D are directly connected.
- **state-prediction-r01-h19** establishes that pressing K2 toggles the track between CD stations.
- **state-prediction-r01-h01** provides classification logic for determining direct/indirect/disconnected relationships.

## Execution Checklist
- **Current Track Check**: Confirm CD track is present in the initial state (`before` contains "CD").
- **Classification Decision**: Since CD track exists, classify as **direct** before pressing K2.
- **Toggle Prediction**: Pressing K2 will remove the CD track, but this analysis focuses solely on the pre-press state.

## Cautions
- Assumes consistent button behavior as per inspection_pairs mapping.
- Requires verifying current track state before applying action.
- Does not account for indirect paths unless explicitly tracked.

Current observations and environment feedback always override this skill.