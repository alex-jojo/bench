# Track Toggle Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD) by evaluating the pre-press relationship state of the CD pair and applying the toggle rule.

## Possible Strategies
1. Identify inspection pair CD from K2 action
2. Check if CD has a direct track (current tracks include CD)
3. Apply toggle rule: remove CD track for direct relationship
4. Preserve all other tracks unchanged

## Retrieved Lessons
- state-prediction-r01-h19: Track toggle pattern based on relationship state (remove direct track for K2 when CD is direct)
- state-prediction-r01-h08: K2 (CD) removes CD track when direct (confirmed by step 3 in trajectory H08)
- state-prediction-r01-h02: Button action rules confirm direct relationships trigger track removal for inspection pair

## Execution Checklist
1. Confirm inspection pair is CD (from K2 action)
2. Verify CD has direct connection (track CD exists in before state)
3. Remove CD track from the map
4. Keep all other tracks (AB, AC, AD, BD, BE, CE, DE) unchanged

## Cautions
- Same action may have different effects in different states (verify pre-press relationship first)
- Only the inspection pair's direct track is modified, not auxiliary tracks
- Do not assume other tracks are affected unless explicitly stated in rules

Current observations and environment feedback always override this skill.