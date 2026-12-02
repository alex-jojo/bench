# Key-Press-G-Right-Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with position case BOTH_RIGHT. Rearrange the two G cards in positions 4–6 according to the color-specific rule for K3.

## Possible Strategies
1. Identify the two G cards in the current queue.  
2. Confirm their positions fall within the RIGHT_HALF (positions 4–6).  
3. Apply the BOTH_RIGHT rearrangement rule for K3 (G): swap the two G cards to positions 5 and 6.  
4. Output the modified queue.

## Retrieved Lessons
- **key-press-color-position-adjustment**: Specifies that for K3 (G) and BOTH_RIGHT, the two G cards are swapped to positions 5 and 6.  
- **state-prediction-q07-h15**: Validates that the rearrangement depends on the position case (BOTH_RIGHT) and color (G).  
- **state-prediction-q07-h11**: Ensures consistency in applying color-specific rules for K3.

## Execution Checklist
- **Locate G cards**: Check the current queue for the two G cards (G4 and G24).  
- **Verify positions**: Confirm both G cards are in positions 4–6 (positions 5 and 6 in this case).  
- **Apply rule**: Swap the two G cards to positions 5 and 6.  
- **Output result**: Return the updated queue with the G cards rearranged.  

## Cautions
- The rearrangement rules depend on the position case (BOTH_RIGHT) and color (G). Ensure the current queue matches the expected positions before applying the rule.  
- If the G cards are not in the RIGHT_HALF, the skill must adjust the position case (e.g., SPLIT or BOTH_LEFT) before applying the rule.  
- The skill assumes the key press is for K3 (G) and the position case is BOTH_RIGHT as specified in the task.  
Current observations and environment feedback always override this skill.