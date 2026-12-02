# Valve Effect Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1, which affects tanks A and B based on their comparison.

## Possible Strategies
1. Compare tanks A and B to determine the comparison result (HIGH, EQUAL, or LOW).
2. Apply V1's fixed effect based on the comparison:
   - HIGH (A > B): A decreases by 1, B remains unchanged.
   - EQUAL/LOW (A = B or A < B): A increases by 1, B remains unchanged.
3. Apply changes simultaneously to all tanks (only A and B are affected by V1).
4. Clamp all tank levels to ≥0 if negative.

## Retrieved Lessons
- **V1 Effect Rules**: 
  - HIGH (A > B): A decreases by 1 (e.g., A=9 → 8).
  - EQUAL/LOW (A = B or A < B): A increases by 1 (e.g., A=4 → 5).
- **Tank Clamping**: If any tank level drops below zero, set it to zero.
- **Single Valve Activation**: Only V1 is active; other valves (V2, V3) have no effect.

## Execution Checklist
1. **Compare A and B**: 
   - A = 9, B = 4 → HIGH (9 > 4).
2. **Apply V1's Effect**:
   - A decreases by 1 → 9 → 8.
   - B remains unchanged → 4.
   - C and D remain unchanged → 0, 0.
3. **Clamp Levels**: 
   - All levels are ≥0, so no changes needed.
4. **Output Result**: [8, 4, 0, 0].

## Cautions
- Only apply V1's effect to tanks A and B. Other valves (V2, V3) are inactive.
- Ensure the comparison is between the correct tanks (A and B for V1).
- If the comparison result is untested (e.g., EQUAL), use the EQUAL/LOW rule.
- Always clamp levels to ≥0 after applying changes.