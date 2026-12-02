# Valve-Driven Tank Level Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 based on pre-valve comparison and fixed valve effects. Specifically, when B > C (HIGH), C increases by 1 while B remains unchanged. Other tanks remain unaffected.

## Possible Strategies
1. Identify tanks connected to V2 (B and C)
2. Evaluate pre-valve comparison (B vs C)
3. Apply V2's fixed effect based on comparison result
4. Calculate new levels for all tanks

## Retrieved Lessons
- V2 (B/C) increases C by 1 when B > C (HIGH) [valve-driven-tank-level-prediction]
- V2's effect is strictly determined by comparison between assigned tanks [state-prediction-tk06-h19]
- Changes are limited to -1, 0, or +1 for all tanks [valve-driven-tank-level-prediction]

## Execution Checklist
1. Confirm active valve is V2
2. Check current levels: A=8, B=7, C=6, D=7
3. Compare B (7) and C (6): B > C (HIGH)
4. Apply V2 effect: C increases by 1 → C=7
5. B remains unchanged (7)
6. A and D remain unchanged (8 and 7)
7. Clamp all values to zero if negative (no changes needed)

## Cautions
- Only apply V2's effect; other valves remain inactive
- Clamp values to zero if negative
- Resolve inconsistencies in trajectory data (e.g., step 8 in state-prediction-tk06-h19) by following majority rule from valve-driven-tank-level-prediction
- Current observations and environment feedback always override this skill