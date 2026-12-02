# Predict Tanks After V1 Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening V1, based on the comparison between tanks A and B.

## Possible Strategies
1. **Compare Tanks A and B**: Determine if A is higher, equal, or lower than B using the given comparison ("LOW" in this case).
2. **Apply V1's Effect**: Use the retrieved skill's rules for V1's LOW comparison (B increases by 1, A remains unchanged).
3. **Update Levels**: Adjust tanks A and B accordingly, then clamp all levels to zero or higher.

## Retrieved Lessons
- **Valve Effect Rules**: For V1 (A/B), LOW (A < B) triggers B to increase by 1.
- **Simultaneous Changes**: All tank adjustments happen at once, with no intermediate steps.
- **Zero Clamping**: Negative levels are set to zero, but this is unnecessary here as all levels remain non-negative.

## Execution Checklist
1. **Verify Input**: Confirm current levels [A=2, B=10, C=0, D=8] and comparison "LOW".
2. **Compare A and B**: Since 2 < 10, the comparison is LOW.
3. **Apply V1's Effect**: 
   - B increases by 1 (B = 10 + 1 = 11).
   - A remains unchanged (A = 2).
4. **Update All Tanks**: 
   - A: 2 → 2 (no change)
   - B: 10 → 11
   - C: 0 → 0 (unaffected by V1)
   - D: 8 → 8 (unaffected by V1)
5. **Validate Non-Negativity**: All levels are ≥ 0, so no clamping is needed.

## Cautions
- Only V1 is active; other valves (V2/V3) have no effect here.
- Ensure the comparison is correctly interpreted (e.g., "LOW" means A < B).
- If the comparison were HIGH or EQUAL, different rules would apply (e.g., A increases by 1 for HIGH).
- This skill assumes the comparison is accurate and directly ties to V1's effect. If the environment provides conflicting feedback, re-evaluate the comparison logic.