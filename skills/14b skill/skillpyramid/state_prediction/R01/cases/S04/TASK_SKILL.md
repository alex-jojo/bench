# Track Toggle Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD) by applying relationship-based toggle rules to the inspection pair.

## Possible Strategies
1. Identify inspection pair CD from K2 button press
2. Classify pre-press relationship state of CD
3. Apply toggle rule: remove track if direct, add track if disconnected
4. Preserve all other tracks unchanged

## Retrieved Lessons
- state-prediction-r01-h19: Track toggle pattern removes direct connections and adds disconnected ones
- state-prediction-r01-h08: Direct relationship with CD triggers removal of CD track
- state-prediction-r01-h02: Button-relationship rules govern track modifications

## Execution Checklist
1. Confirm current tracks include CD (direct connection)
2. Classify CD relationship as "direct"
3. Apply rule: Remove CD track
4. Maintain all other tracks (AB, AC, AD, BD, BE, DE)

## Cautions
- Only the inspection pair's direct track is modified
- Assumes consistent toggle pattern across all buttons
- Requires accurate relationship classification

Current observations and environment feedback always override this skill.