# Predict Track Edit for K3 (BE)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict track modifications after pressing K3 (BE inspection pair) based on pre-press relationship status, using validated rules from state-prediction-r12-h12 and state-prediction-r12-h20.

## Possible Strategies
1. Determine BE relationship in initial state (direct/indirect/disconnected)
2. Apply rule-based edit for K3 based on relationship:
   - Direct: Remove BE track
   - Indirect: Remove BD track (observed in H12 step 5)
   - Disconnected: Add BD track (observed in H12 step 4)

## Retrieved Lessons
- From state-prediction-r12-h12: K3 removes BD when BE is indirectly connected (H12 step 5)
- From state-prediction-r12-h20: K3 removes BE track when directly connected (H20 step 6)

## Execution Checklist
1. Check if BE track exists in current map (direct relationship)
   - Current tracks: AB, AC, AE, BC, BD, BE, CD, CE, DE → BE exists
2. Apply rule for K3+direct: Remove BE track
3. Update track map by removing BE
4. Final track map: AB, AC, AE, BC, BD, CD, CE, DE

## Cautions
- Rules for K3+direct are validated in H20 step 6 (removed BE when direct)
- Indirect cases require checking for BD track presence
- Conflicting rules in other skills (e.g., H02 suggests adding AD) are not validated in current context

Current observations and environment feedback always override this skill.