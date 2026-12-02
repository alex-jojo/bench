# Key-Color Queue Rearrangement Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color R and case BOTH_LEFT, applying the rearrangement rules for color-position cases.

## Possible Strategies
1. Identify the color assigned to K1 (R).  
2. Locate both R cards in the current queue.  
3. Verify their positions match the case (BOTH_LEFT: positions 1–3).  
4. Apply the rearrangement rule for BOTH_LEFT: swap the R cards with the first and third positions.  
5. Output the resulting queue state.

## Retrieved Lessons
- **Key-Color Queue Rearrangement**: Systematic rearrangement based on color and position cases.  
- **State-Prediction-Q04-H07**: BOTH_LEFT swaps R cards with first and third positions.  
- **State-Prediction-Q04-H02**: Case-based positioning rules for color swaps.  

## Execution Checklist
1. **Confirm color**: K1 → R.  
2. **Locate R cards**: Positions 1 (R41) and 2 (R73).  
3. **Check case**: Both R cards in positions 1–3 → BOTH_LEFT.  
4. **Apply rule**: Swap R41 (position 1) with B78 (position 3).  
5. **Output queue**: [B78, R73, R41, B69, G74, G8].  

## Cautions
- Case rules apply strictly; unchanged queues still count as actions.  
- Color positions must match case definitions (1–3 vs 4–6 vs split).  
- Verify that the rearrangement rule is consistent with the current case and color.  

Current observations and environment feedback always override this skill.