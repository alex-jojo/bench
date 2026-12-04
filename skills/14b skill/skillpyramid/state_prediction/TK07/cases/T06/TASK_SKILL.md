# Valve Action State Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Evaluate the comparison state between assigned tanks for the specified valve using the `valve-comparison-state-evaluator` skill. Apply pre-defined level changes based on the comparison state and valve type. Clamp any negative levels to zero.

## Retrieved Lessons
- **state-prediction-tk07-h07**: For V2 (B-C) with LOW (B < C), decrease A by 1, increase B by 1, decrease C by 1.
- **valve-comparison-state-evaluator**: Determines if B < C for V2 by comparing levels directly.
- **state-prediction-tk07-h01**: Confirms V2 LOW (B < C) triggers changes to A, B, and C.

## Execution Checklist
1. **Evaluate Comparison State**: Use `valve-comparison-state-evaluator` to confirm B < C for V2.  
   - Given before = [4, 3, 6, 4], V2 compares B=3 and C=6 → LOW.
2. **Apply Valve-Specific Rules for V2-LOW**:
   - Decrease A by 1: 4 → 3
   - Increase B by 1: 3 → 4
   - Decrease C by 1: 6 → 5
   - D remains unchanged: 4
3. **Clamp Negative Values**: No negative levels in this case.
4. **Return Updated Levels**: [3, 4, 5, 4]

## Cautions
- Only apply rules for tested comparison states (e.g., V2-LOW). Unobserved cases (e.g., V2-EQUAL) are not generalized.
- Ensure the comparison state is evaluated before applying changes.
- Clamp all levels to ≥0 after applying changes.

Current observations and environment feedback always override this skill.