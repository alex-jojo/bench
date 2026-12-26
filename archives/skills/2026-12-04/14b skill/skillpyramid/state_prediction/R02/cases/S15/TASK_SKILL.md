# Track State Prediction for K3 Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 button once, following the toggle rule for the BE inspection pair

## Possible Strategies
1. Identify K3's assigned inspection pair (BE)
2. Check current presence of BE track
3. Toggle BE track's presence (add if absent, remove if present)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r02-h03: K3 consistently toggles BE track presence in multiple observed instances
- From state-prediction-r02-h04: K3 toggles BE track in steps 4-6 of H04 (adds when absent, removes when present)
- From state-prediction-r02-h13: K3 toggles BE track in step 5 of H13 (adds BE when absent)

## Execution Checklist
1. Confirm initial tracks: AB, AD, AE, BC, BD, BE, CD
2. Identify K3's inspection pair: BE
3. Check if BE is present (yes, in initial tracks)
4. Toggle BE track: remove it from the map
5. Maintain all other tracks unchanged

## Cautions
- Ensure toggle operation only affects the BE pair
- Maintain all other tracks exactly as in the initial observation
- Verify that the same button press produces consistent results for the same pair
- Some inconsistent observations (e.g., K3 adding DE in H12) may indicate edge cases or data anomalies

Current observations and environment feedback always override this skill.