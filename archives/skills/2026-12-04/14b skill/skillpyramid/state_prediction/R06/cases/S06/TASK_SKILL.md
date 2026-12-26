# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after pressing a button in a station network with inspection pairs.

## Possible Strategies
- Identify the button's assigned track pair from `inspection_pairs`.
- Check if the pair's track exists in the current map.
- Toggle the presence of the track pair (add if absent, remove if present).
- Maintain all other tracks unchanged.

## Retrieved Lessons
- From state-prediction-r06-h17: Pressing a button toggles the track between the inspection pair's stations (e.g., K3 reliably toggles BE).
- From state-prediction-r06-h08: K1 adds CD when pressed, and K3 consistently toggles BE.
- From state-prediction-r06-h18: K2 should toggle CD directly, though earlier inconsistencies suggest environment-specific behavior.

## Execution Checklist
1. **Identify inspection pair for K2**: CD (from `inspection_pairs`).
2. **Check current track map**: Before state includes AB, AC, AE, BD, CE, DE.
3. **Determine CD's presence**: CD is not in the before state.
4. **Toggle CD**: Add CD to the track map.
5. **Maintain other tracks**: AB, AC, AE, BD, CE, DE remain unchanged.

## Cautions
- Earlier trajectories show K2 sometimes affecting non-CD tracks (e.g., AC, DE). However, the problem statement specifies that the same button and relationship always select the same edit, so CD should be toggled here.
- Ensure the classification of CD before the press: C and D are indirectly connected via E (C-E-D), so classification is "indirect".

Current observations and environment feedback always override this skill.