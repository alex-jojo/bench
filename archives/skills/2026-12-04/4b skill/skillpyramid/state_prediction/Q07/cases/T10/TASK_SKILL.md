# Key-Press-B-Color-Left-Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a key press for K1 (blue) in the BOTH_LEFT position case, rearranging the two blue cards according to color-specific rules and output the resulting queue.

## Possible Strategies
1. Identify the two blue cards in the current queue.  
2. Confirm they are in positions 1–3 (BOTH_LEFT case).  
3. Apply the rearrangement rule for K1 (B) in BOTH_LEFT: swap blue cards to positions 2 and 4.  
4. Generate the predicted queue state after the press.

## Retrieved Lessons
- **key-press-color-position-adjustment**: Provides color-specific rearrangement rules for K1 (B) in BOTH_LEFT case.  
- **state-prediction-q07-h15**: Guides the identification of blue cards and position case verification.  
- **state-prediction-q07-h11**: Ensures consistent delegation of rearrangement logic to the shared utility skill.

## Execution Checklist
- **Locate blue cards**: Identify the two blue cards in the queue (B49 and B35).  
- **Verify position case**: Confirm both are in positions 1–3 (B49 at position 2, B35 at position 3).  
- **Apply rearrangement**: Swap blue cards to positions 2 and 4 (B49 stays at 2, B35 moves to 4).  
- **Output updated queue**: The queue becomes [G49, B49, G9, B35, R44, R39].  

## Cautions
- Assumes the position case (BOTH_LEFT) is correctly applied.  
- If blue cards are not in the expected positions, the skill may fail to predict the correct rearrangement.  
- The skill relies on the color-specific rules from `key-press-color-position-adjustment` and does not execute actual key presses.  

Current observations and environment feedback always override this skill.