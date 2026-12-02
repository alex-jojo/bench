# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify Valve Assignment**: V1 affects tanks A and B; V2 affects B and C; V3 affects C and D.
2. **Evaluate Comparison**: Determine if the left tank is HIGH (greater), EQUAL (same), or LOW (less) than the right tank.
3. **Apply Valve Effects**: Use pre-defined rules for the specified valve based on the comparison result.
4. **Clamp Values**: Ensure all tank levels are non-negative after applying changes.

## Retrieved Lessons
- **V1 (A/B)**: When A < B (LOW), B decreases by 1; A remains unchanged.
- **V2 (B/C)**: When B < C (LOW), D increases by 1; B and C remain unchanged.
- **V3 (C/D)**: When C < D (LOW), D increases by 1; C remains unchanged.

## Execution Checklist
1. **Check Valve Assignment**: Confirm the valve's assigned tanks (A/B for V1).
2. **Compare Tanks**: Evaluate the comparison (A < B for LOW).
3. **Apply Effect**: Decrease B by 1 (A remains unchanged).
4. **Clamp Values**: Ensure all tanks are ≥ 0 (no negative values in this case).

## Cautions
- Only the specified valve is active; other valves have no effect.
- Inconsistent rules in retrieved skills may indicate data anomalies; follow the problem's explicit instructions.
- Always verify the comparison result before applying effects.
Current observations and environment feedback always override this skill.