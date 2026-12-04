# Queue Prediction for K1 (Green) - BOTH_LEFT Case  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K1 (which inspects green cards) when both green cards are in the left half (positions 1–3) for instance Q08.  

## Possible Strategies  
1. Identify the two green cards in the current queue.  
2. Confirm they are in positions 1–3 (BOTH_LEFT case).  
3. Apply the predefined rule for K1/BOTH_LEFT from instance Q08, which swaps the two green cards within the left half.  

## Retrieved Lessons  
- **color-position-inspection-and-action**: Provides atomic logic to identify color pairs and configurations.  
- **state-prediction-q08-h05**: Specifies that for K1/SPLIT, positions 1 and 4 are swapped, implying position-based rules for K1.  
- **state-prediction-q08-h16**: Indicates that rules for K1/BOTH_LEFT must be derived from instance-specific configurations.  

## Execution Checklist  
1. **Identify green cards**: From the queue `[G90, B66, G94, R16, B78, R9]`, green cards are **G90** (position 1) and **G94** (position 3).  
2. **Verify configuration**: Both are in positions 1–3 → **BOTH_LEFT**.  
3. **Apply rule**: For K1/BOTH_LEFT in Q08, swap the two green cards within the left half (positions 1 and 3).  
   - **Before**: `[G90, B66, G94, R16, B78, R9]`  
   - **After**: `[G94, B66, G90, R16, B78, R9]`  

## Cautions  
- Rules for K1/BOTH_LEFT are instance-specific and not explicitly documented in the provided context.  
- If the rule differs from the assumed swap (e.g., no swap or different positions), the prediction will fail.  
- Always verify the rule against the instance’s predefined behavior if available.  

Current observations and environment feedback always override this skill.