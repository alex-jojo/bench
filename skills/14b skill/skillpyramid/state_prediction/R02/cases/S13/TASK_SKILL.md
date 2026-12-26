# Track Edit Predictor for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB) by evaluating the pre-press relationship between A and B and applying the corresponding rule-based edit.

## Possible Strategies
1. Evaluate the pre-press relationship between A and B using graph connectivity analysis
2. Apply the rule-based edit determined by the inspection pair (AB) and its relationship state
3. Update the track map with the resulting configuration after the single button press

## Retrieved Lessons
- From state-prediction-r02-h12: When K1 is pressed and AB is indirectly connected, the direct track AB should be added
- From state-prediction-r02-h13: K1 button press rules depend on the pre-press relationship state of AB
- From state-prediction-r02-h03: When AB is directly connected, pressing K1 adds CD to the track map

## Execution Checklist
1. Confirm current track map contains AB (direct connection between A and B)
2. Classify AB relationship as "direct" since AB is explicitly present
3. Apply rule: When AB is direct, pressing K1 adds CD to the track map
4. Update the track map by adding CD while preserving all existing tracks

## Cautions
- This rule applies specifically when AB is directly connected (track AB exists)
- The rule to add CD when AB is direct comes from observed trajectory data and may require validation
- Ensure no other tracks are modified besides the rule-specified edit
- If CE exists in the track map, it might be removed instead (alternative rule from other trajectories)

Current observations and environment feedback always override this skill.