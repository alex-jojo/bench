# Valve Effect Prediction for TK08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening valve V3, based on the comparison state (LOW) between connected tanks C and D.

## Possible Strategies
1. Identify connected tanks for V3 (C and D)
2. Use valve-comparison-logic to confirm comparison state is LOW (C < D)
3. Apply V3-specific rules for LOW state from state-prediction-tk08-h15
4. Calculate new levels with zero-boundary check

## Retrieved Lessons
- **valve-comparison-logic**: Confirms comparison state (LOW) for C (6) < D (7)
- **state-prediction-tk08-h15**: V3 LOW rule = C-1, D+1
- **state-prediction-tk08-h03**: Additional context about A-level changes (not applicable here)

## Execution Checklist
1. Validate valve-to-tanks mapping: V3 connects C (LEFT) and D (RIGHT)
2. Confirm comparison state: C (6) < D (7) → LOW
3. Apply V3 LOW rule: 
   - C = max(6 - 1, 0) = 5
   - D = 7 + 1 = 8
   - A and B remain unchanged (6, 7)
4. Final levels: [6, 7, 5, 8]

## Cautions
- Only applies to V3 with LOW comparison state (C < D)
- Does not modify A and B for V3 actions
- Untested scenarios (e.g., V3 HIGH) may have different rules

Current observations and environment feedback always override this skill.