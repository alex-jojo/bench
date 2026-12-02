# Valve Effect Prediction for Tank 10 (H14)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Analyze the comparison result between the valve's assigned tanks (B and C for V2).
2. Apply the predefined effect based on the comparison (EQUAL for V2).
3. Update the affected tanks' levels simultaneously.
4. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **Valve V2 (B-C):** When comparison is EQUAL, B decreases by 1 and C remains unchanged (from state-prediction-tk10-h12).
- **Simultaneous changes:** All tank updates occur together, with no intermediate steps (valve-effects-based-on-tank-comparisons).
- **Clamping rules:** Negative values are set to zero (from problem description).

## Execution Checklist
- **Check comparison:** B (7) and C (7) are equal.
- **Apply V2 effect:** B decreases by 1 → 6, C remains 7.
- **Update tanks:** A and D are unaffected.
- **Clamp values:** All levels are non-negative, so no changes needed.

## Cautions
- Assumes consistent valve effect rules across comparisons; may need adjustment if environmental feedback contradicts expected deltas.
- Conflicts in trajectory data (e.g., step 2 of state-prediction-tk10-h12) may require re-evaluation of rules.
- Only the specified valve is active; other valves have no effect.

Current observations and environment feedback always override this skill.