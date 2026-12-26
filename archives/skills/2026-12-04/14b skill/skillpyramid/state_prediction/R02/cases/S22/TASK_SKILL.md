# Track State Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after toggling inspection pair tracks (AB, CD, BE) based on button presses

## Possible Strategies
1. Identify target pair from inspection_pairs mapping
2. Check current presence of target track in before state
3. Toggle track state (add if absent, remove if present)
4. Preserve all non-target tracks
5. Classify pre-press relationship (direct/indirect/disconnected)

## Retrieved Lessons
- From state-prediction-r02-h03: Button presses toggle the track between their assigned inspection pair (K1=AB, K2=CD, K3=BE)
- From state-prediction-r02-h13: K3 toggles BE track (confirmed in step 5 of H13)
- From state-prediction-r02-h04: K3 toggles BE track (confirmed in steps 4-6 of H04)

## Execution Checklist
1. Identify inspection pair for K3: BE
2. Check if BE is present in before state: Yes (BE is in ["AB", "AE", "BC", "BD", "BE", "CE", "DE"])
3. Toggle BE track: Remove BE from track list
4. Maintain all other tracks: AB, AE, BC, BD, CE, DE
5. Classify pre-press relationship: Direct (BE track was present)

## Cautions
- Toggle operations may create/disconnect paths, requiring connectivity re-evaluation even if track state changes directly
- Some trajectories show inconsistencies (e.g., K3 adding DE instead of BE in H12), but the majority of evidence supports direct toggling of inspection pair tracks
- Classification depends solely on pre-press state, not post-press changes

Current observations and environment feedback always override this skill.