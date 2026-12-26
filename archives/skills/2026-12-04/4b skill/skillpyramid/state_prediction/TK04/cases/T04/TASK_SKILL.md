# Valve Effect Prediction Based on B-C Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V2 when the comparison between B and C is LOW.

## Possible Strategies
1. **Confirm Comparison**: Verify that B (5) is less than C (8), indicating a LOW comparison.
2. **Apply V2's LOW Effect**: D increases by 1, while B and C remain unchanged.
3. **Calculate New Levels**: Apply the effect to all tanks simultaneously.
4. **Clamp to Zero**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve Effect Determination**: For V2 with LOW comparison, D increases by 1.
- **Simultaneous Changes**: All tank adjustments happen at once.
- **Non-Negativity**: Clamp values to zero if negative.

## Execution Checklist
- **Check Comparison**: B (5) < C (8) → LOW.
- **Apply V2 Effect**: D increases by 1 → D = 1 + 1 = 2.
- **Update Tanks**: A=9, B=5, C=8, D=2.
- **Validate Non-Negativity**: All values are ≥ 0.

## Cautions
- Only V2 is active; other valves have no effect.
- Effects are strictly based on the comparison between assigned tanks (B/C for V2).
- If the comparison were HIGH or EQUAL, different adjustments would apply (e.g., B/C changes for HIGH, or B/C/D changes for EQUAL).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.