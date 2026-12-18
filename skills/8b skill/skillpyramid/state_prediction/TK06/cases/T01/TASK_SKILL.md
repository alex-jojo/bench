# Valve Action Prediction for V2-HIGH

## Purpose
Predict the resulting water levels in all four tanks after opening valve V2 with a HIGH comparison case, applying standardized delta vectors to all tanks simultaneously.

## Possible Strategies
1. Confirm valve action is V2 (connected to tanks B and C)
2. Compare B=7 and C=6 to verify HIGH status (7>6)
3. Retrieve delta vector for V2-HIGH case: [0, 0, +1, -1] (from state-prediction-tk06-h09)
4. Apply delta vector to all tanks with zero-clamping

## Retrieved Lessons
- Use delta vector [0, 0, +1, -1] for V2-HIGH based on state-prediction-tk06-h09
- Apply delta simultaneously to all four tanks as per apply-delta-vector-based-on-comparison
- Clamp values to zero if negative (not needed here)

## Execution Checklist
- Confirm valve is V2 (action parameter)
- Verify B=7 > C=6 for HIGH comparison
- Apply delta [0, 0, +1, -1] to [8,7,6,7]
- Calculate new levels: 
  - A: 8+0=8
  - B: 7+0=7
  - C: 6+1=7
  - D: 7-1=6
- Output final levels [8,7,7,6]

## Cautions
- Assumes correct delta vector for V2-HIGH case
- No negative values to clamp in this scenario
- Validates comparison case before delta application

Current observations and environment feedback always override this skill.