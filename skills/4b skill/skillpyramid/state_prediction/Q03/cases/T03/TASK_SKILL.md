# Predict K2 Split Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (R) with SPLIT positioning, based on the current queue configuration.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Confirm their positions match the SPLIT case (one in left half, one in right half).  
3. Apply the specific rearrangement rule for K2 (R) with SPLIT: swap R cards with middle positions (3 and 4).  
4. Output the predicted queue after the rearrangement.

## Retrieved Lessons
- **color-based-card-rearrangement**: General rules for color-specific positioning (SPLIT: move left to front, right to back).  
- **state-prediction-q03-h03**: Specific rule for K2 (R) with SPLIT: swap R cards with middle positions (3 and 4).  

## Execution Checklist
1. **Locate R cards**: Current queue is [G37, R60, B28, G89, B21, R89]. R cards are at positions 2 (R60) and 6 (R89).  
2. **Confirm SPLIT case**: R60 is in left half (pos 2), R89 is in right half (pos 6).  
3. **Apply K2 (R) SPLIT rule**: Swap R60 (pos 2) with B28 (pos 3), and R89 (pos 6) with G89 (pos 4).  
4. **Output predicted queue**: [G37, B28, R60, R89, B21, G89].  

## Cautions
- Assumes consistent application of the SPLIT rule for K2.  
- If environment feedback contradicts this prediction, adjust the rule (e.g., if the R cards remain unchanged, the terminal reward may be triggered).  
- The terminal reward (1) is achieved only if the queue matches the goal state after the press.  
Current observations and environment feedback always override this skill.