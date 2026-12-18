# Predict K1 Rearrangement (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when both R cards are in the left half (positions 1-3).

## Possible Strategies
1. Identify the target color (R) for K1
2. Verify BOTH_LEFT case (both cards in positions 1-3)
3. Execute rotation of right half (positions 4-6) left by one position
4. Predict resulting queue state

## Retrieved Lessons
- **K1 BOTH_LEFT Rule**: Rotate the right half (positions 4-6) left by one position when both R cards are in the left half. This was observed in trajectory H06 where pressing K1 transformed [G44, B65, B34] to [B65, B34, G44].
- **Card Positioning**: The left half (positions 1-3) remains unchanged while the right half undergoes rotation.
- **Verification**: Confirm the rotation by comparing the new right half with the original positions.

## Execution Checklist
1. **Verify Case**: Confirm both R cards are in positions 1-3 (current queue: R38 at 1, R36 at 3)
2. **Identify Right Half**: Extract positions 4-6: B25, G86, B17
3. **Rotate Right Half**: 
   - Move position 4 (B25) to position 6
   - Move position 5 (G86) to position 4
   - Move position 6 (B17) to position 5
4. **Construct New Queue**: 
   - Left half remains: R38, G57, R36
   - Rotated right half: G86, B17, B25
5. **Final Queue**: [R38, G57, R36, G86, B17, B25]

## Cautions
- This rule assumes the right half is rotated left by one position
- No action_space commands available for execution
- Verify the rotation pattern with observed examples from trajectory H06

Current observations and environment feedback always override this skill.