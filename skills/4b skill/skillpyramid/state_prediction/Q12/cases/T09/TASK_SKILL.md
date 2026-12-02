# Predict Queue After K1 Press with B Case: BOTH_LEFT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color B) with the BOTH_LEFT positional case, applying color-specific rearrangement rules.

## Possible Strategies
1. **Identify Target Cards**: Locate the two B cards in the current queue.  
2. **Verify Positional Case**: Confirm both B cards are in positions 1–3 (BOTH_LEFT).  
3. **Apply Rearrangement Rule**: Swap the two B cards within the left half (positions 1–3).  
4. **Generate Predicted Queue**: Output the modified queue after the rearrangement.

## Retrieved Lessons
- **Color-specific key-driven card rearrangement**: When both cards are in the same half (BOTH_LEFT), swap their positions.  
- **State-prediction-q12-h09**: For BOTH_LEFT, swap cards in the same half; for SPLIT, move the left card to the front.  
- **Color-specific key-driven card rearrangement-based-on-positional-cases**: Use consistent rules for the same key and case.

## Execution Checklist
1. **Identify B Cards**: Check the current queue for two cards with color B.  
   - Current queue: G23, B35, B36, R21, R80, G98 → B cards are at positions 2 and 3.  
2. **Verify Positional Case**: Confirm both B cards are in positions 1–3 (BOTH_LEFT).  
3. **Apply Swap Rule**: Swap the two B cards (positions 2 and 3).  
4. **Generate Output**: The new queue becomes G23, B36, B35, R21, R80, G98.  

## Cautions
- **Positional Accuracy**: Ensure B cards are indeed in positions 1–3; if not, the case analysis may fail.  
- **Consistency**: The same key (K1) and case (BOTH_LEFT) must use the same rearrangement rule.  
- **Environment Feedback**: Current queue state must be accurately analyzed before applying rules.  

Current observations and environment feedback always override this skill.