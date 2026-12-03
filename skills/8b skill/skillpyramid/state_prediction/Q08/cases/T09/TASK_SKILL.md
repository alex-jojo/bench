# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (green) with a split position case for the target color.

## Possible Strategies
1. Confirm green cards are in split positions (one in 1-3, one in 4-6).
2. Apply K1-specific rearrangement for split case: swap rightmost card in second half (positions 4-6) with leftmost card in first half (positions 1-3).
3. Calculate new queue configuration based on movement rules.

## Retrieved Lessons
- **K1/G Split Case Handling**: When both green cards are in split positions, pressing K1 swaps the rightmost card in the second half (position 4) with the leftmost card in the first half (position 1).
- **Position-Case Detection**: Use shared logic to verify split case before applying movement.
- **Action Cost Consideration**: Account for action cost even if queue appears unchanged.

## Execution Checklist
1. **Validate Split Case**: Confirm green cards are in positions 1-3 and 4-6.  
   - Current queue: R90 (pos1), G81 (pos2), B46 (pos3), G83 (pos4), R53 (pos5), B68 (pos6).  
   - Green cards at positions 2 (G81) and 4 (G83) → SPLIT case confirmed.

2. **Apply K1 Movement Rule**:  
   - Swap rightmost card in second half (G83 at pos4) with leftmost card in first half (R90 at pos1).  
   - New queue: [G83, G81, B46, R90, R53, B68].

3. **Verify Outcome**:  
   - Check if movement aligns with split case rules.  
   - Confirm queue reflects applied rearrangement.

## Cautions
- Ensure split case validation before applying movement.  
- Account for action cost even if queue appears unchanged.  
- Movement rules are task-specific and must be customized for K1/G pairs.  

Current observations and environment feedback always override this skill.