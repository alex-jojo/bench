# Track Connectivity Prediction Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as direct, indirect, or disconnected based on track presence and existing routes before a button press.

## Possible Strategies
1. Check if the direct track between the pair exists in the current map
2. If not, evaluate if an indirect path exists through other tracks
3. Apply the toggle rule to predict post-press track state

## Retrieved Lessons
- The button press toggles the track between the inspection pair stations (K1 toggles AB)
- Direct tracks override indirect connectivity in classification
- The current track map includes AB, AC, AD, AE, BD

## Execution Checklist
- **Verify direct track presence**: AB is already present in the initial tracks
- **Classify relationship**: Direct track exists → classify as "direct"
- **Predict toggle effect**: Pressing K1 will remove AB track

## Cautions
- The classification is based on the current state before the press
- The toggle operation will remove the existing AB track
- Other tracks (AC, AD, AE, BD) remain unchanged

Current observations and environment feedback always override this skill.