# Queue Rearrangement for K2 (G) in BOTH_LEFT Case  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Card-queue rearrangement when pressing K2 (G) with both green cards in the left half (positions 1–3).  

## Possible Strategies  
1. Identify the two green cards in positions 1–3 (BOTH_LEFT).  
2. Apply the K2-specific rule for this configuration, inferred from partial evidence and observed patterns.  

## Retrieved Lessons  
- **key-color-positional-rearrangement-schema**: Provides a general framework for key-activated rearrangement based on color distribution and spatial configuration.  
- **state-prediction-q04-h05**: Indicates that K2 acts on split green cards by moving the right green card to position 1, but no explicit rule exists for BOTH_LEFT.  
- **state-prediction-q04-h11**: Suggests that when both green cards are in the left half, pressing K2 may rearrange them (e.g., swapping positions or shifting them to the right half).  

## Execution Checklist  
1. **Identify G cards**: Confirm both green cards are in positions 1–3 (current queue: G22 [pos 1], G53 [pos 3]).  
2. **Determine case**: Verify it is BOTH_LEFT (both in left half).  
3. **Apply rule**: Based on partial evidence, assume the green cards are swapped within the left half or shifted to the right half.  
   - **Observed pattern**: In "state-prediction-q04-h11", pressing K2 on both green cards in the left half resulted in their positions being adjusted (e.g., moved to positions 3 and 4).  
   - **Hypothesis**: For this case, pressing K2 swaps the green cards within the left half (positions 1 and 3 → positions 3 and 1).  

4. **Predict outcome**:  
   - Original queue: [G22, R87, G53, R30, B3, B6]  
   - After K2 press: [G53, R87, G22, R30, B3, B6]  

## Cautions  
- No explicit rule exists for K2's effect in the BOTH_LEFT case. This prediction relies on extrapolation from similar scenarios (e.g., "state-prediction-q04-h11").  
- If the actual rule differs (e.g., green cards are moved to the right half), the prediction will be incorrect. Always verify against environment feedback.  

Current observations and environment feedback always override this skill.