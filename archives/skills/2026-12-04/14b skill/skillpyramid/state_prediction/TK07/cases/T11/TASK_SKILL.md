# Valve Action State Predictor (TK07)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
1. Use the valve-comparison-state-evaluator to determine the comparison state for the specified valve's assigned tanks.
2. Apply predefined level changes based on the valve type and comparison state.
3. Clamp any negative tank levels to zero.

## Retrieved Lessons
- **valve-comparison-state-evaluator**: Provides comparison state evaluation methodology (HIGH/EQUAL/LOW) for V1 (A-B), V2 (B-C), and V3 (C-D).
- **state-prediction-tk07-h01**: Defines rules for V1 (A-B) when LOW (A < B) → decrease B by 1, increase C by 1.
- **state-prediction-tk07-h20**: Confirms V1's HIGH (A > B) → decrease B by 1, increase C by 1. Implies symmetric behavior for LOW case (A < B) based on observed patterns.

## Execution Checklist
1. **Evaluate Comparison State**:
   - For V1 (A-B): Compare A (5) and B (8) → LOW (A < B).
2. **Apply Valve-Specific Rules**:
   - **V1 (A-B) with LOW (A < B)**: Decrease B by 1 (from 8 → 7), increase C by 1 (from 9 → 10).
3. **Clamp Negative Values**:
   - No tank levels fall below zero.
4. **Output Final Levels**:
   - A: 5 (unchanged), B: 7 (8 - 1), C: 10 (9 + 1), D: 2 (unchanged).

## Cautions
- Rules for V1's LOW case are inferred from observed patterns (e.g., "state-prediction-tk07-h01") but lack explicit documentation in all retrieved skills.
- Unresolved cases (e.g., V1 EQUAL, V2 HIGH) require additional data and should not be assumed.
- Always verify against the current task's constraints: only the specified valve (V1) operates, and changes apply to all tanks simultaneously.

Current observations and environment feedback always override this skill.