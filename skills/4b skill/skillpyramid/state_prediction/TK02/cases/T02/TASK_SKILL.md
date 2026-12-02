# Valve Effect Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2, given the current levels and the comparison between tanks B and C.

## Possible Strategies
1. Compare tanks B and C to determine the comparison result (HIGH, EQUAL, or LOW).
2. Apply the specific effect of V2 based on the comparison result.
3. Update the levels of tanks B and C according to the valve's effect.
4. Ensure all tank levels remain non-negative after adjustments.

## Retrieved Lessons
- **V2 Effect for EQUAL (B = C):** According to the skill `state-prediction-tk02-h13`, when B equals C, B increases by 1.
- **General Valve Logic:** The skill `valve-comparison-pattern` confirms that valve effects are determined by the comparison between assigned tanks.

## Execution Checklist
1. **Compare tanks B and C:** Check if B > C (HIGH), B = C (EQUAL), or B < C (LOW).
2. **Apply V2's effect:**
   - If **EQUAL (B = C):** Increase B by 1. C remains unchanged.
   - If **HIGH (B > C):** Decrease B by 1. C remains unchanged.
   - If **LOW (B < C):** Increase C by 1. B remains unchanged.
3. **Update tank levels:**
   - Adjust B and C based on the comparison result.
   - Clamp all tank levels to ≥0 if negative.
4. **Verify results:** Ensure the updated levels match the expected outcome.

## Cautions
- Only one valve can be active at a time. Ensure no other valves are opened during this prediction.
- The comparison between B and C must be evaluated before applying the valve's effect.
- If the comparison is not fully observed (e.g., untested cases), use the most relevant rule from retrieved skills.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.