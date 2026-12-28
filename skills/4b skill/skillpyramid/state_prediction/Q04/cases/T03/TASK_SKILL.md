# Color-Driven Card Rearrangement for K3 (Blue) with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Blue) with BOTH_LEFT case, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify Blue cards in the current queue.  
2. Confirm both Blue cards are in positions 1–3 (BOTH_LEFT case).  
3. Apply the rearrangement rule for K3 in BOTH_LEFT: swap the two Blue cards.  
4. Output the modified queue.

## Retrieved Lessons
- **K3 (Blue) in BOTH_LEFT**: Swap the two Blue cards when they are in positions 1–3 (e.g., from `["B20", "B89"]` to `["B89", "B20"]`).  
- **K3 (Blue) in BOTH_RIGHT**: Move Blue cards to positions 3 and 5 (from state-prediction-q04-h05).  
- **K3 (Blue) in SPLIT**: No action (from state-prediction-q04-h14).  

## Execution Checklist
- **Step 1**: Locate both Blue cards in the current queue.  
  - Current queue: `["R29", "B20", "B89", "R31", "G37", "G35"]`.  
  - Blue cards are at positions 2 and 3 (B20 and B89).  
- **Step 2**: Verify the case is BOTH_LEFT (both cards in positions 1–3).  
- **Step 3**: Swap the two Blue cards.  
  - New queue: `["R29", "B89", "B20", "R31", "G37", "G35"]`.  
- **Step 4**: Confirm the queue matches the predicted state.  

## Cautions
- Assumes the same rearrangement rule applies for the same key and case.  
- If Blue cards are not in the expected positions, no action is taken.  
- Rules for K3 in SPLIT cases (e.g., state-prediction-q04-h14) may require separate handling.  

Current observations and environment feedback always override this skill.