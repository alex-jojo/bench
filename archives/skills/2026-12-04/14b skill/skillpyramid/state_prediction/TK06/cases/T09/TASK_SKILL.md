# Valve State Prediction for V3 HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks [A, B, C, D] after opening V3 when C > D (HIGH comparison state)

## Possible Strategies
1. Identify V3's connected tanks (C and D)
2. Confirm HIGH comparison (C > D)
3. Apply rule from state-prediction-tk06-h05: When C is HIGH compared to D, opening V3 increases B by 1, decreases C by 1, and increases D by 1
4. Clamp any negative levels to zero

## Retrieved Lessons
- From state-prediction-tk06-h05: Confirmed that when C is HIGH compared to D (e.g., [7,6]), opening V3 increases B by 1, decreases C by 1, and increases D by 1
- From valve-driven-state-prediction-pattern: Changes apply to all tanks simultaneously, not just connected ones

## Execution Checklist
1. Verify initial levels: [A=1, B=5, C=7, D=5]
2. Confirm V3 connects C and D
3. Compare C (7) and D (5) → HIGH (C > D)
4. Apply rule: 
   - B = 5 + 1 = 6
   - C = 7 - 1 = 6
   - D = 5 + 1 = 6
   - A remains unchanged at 1
5. Clamp all values to ≥0 (not needed here)
6. Final levels: [1, 6, 6, 6]

## Cautions
- No explicit rules for V3 HIGH in retrieved skills; this solution is inferred from h05's HIGH case for V3
- Untested scenarios: V3 EQUAL (C=D) and V3 LOW (C<D) cases
- Ensure changes apply to all tanks simultaneously as per valve-driven-state-prediction-pattern

Current observations and environment feedback always override this skill.