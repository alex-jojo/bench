# Predict Queue After K2 Press with R Color and Right Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with color R and case BOTH_RIGHT, following color-position constraints and key-specific rearrangement rules.

## Possible Strategies
1. Identify R cards in the current queue.  
2. Confirm their positions (BOTH_RIGHT: both in positions 4–6).  
3. Apply K2 press rule for BOTH_RIGHT: swap the second R card (higher position) with position 3.  
4. Generate the predicted queue state.  

## Retrieved Lessons
- **K2 (R) - BOTH_RIGHT**: When both R cards are in positions 4–6, the second R card (higher position) swaps with position 3.  
- **Queue Constraints**: The queue must always contain six distinct cards.  
- **Budget Cost**: Pressing a key costs one action even if the queue remains unchanged.  

## Execution Checklist
1. **Locate R cards**: Check current queue for R cards.  
   - Current queue: [G47, G18, B8, R87, R96, B59].  
   - R cards are at positions 4 (R87) and 5 (R96).  

2. **Confirm case**: Both R cards are in positions 4–6 → **BOTH_RIGHT**.  

3. **Apply K2 press rule**: Swap the second R card (R96 at position 5) with position 3 (B8).  
   - New positions:  
     - Position 3: R96  
     - Position 4: B8  

4. **Generate predicted queue**:  
   - [G47, G18, R96, B8, R87, B59].  

## Cautions
- **Case dependency**: The rearrangement rule depends on the case (BOTH_RIGHT).  
- **Budget cost**: Even if the queue remains unchanged, pressing K2 costs one action.  
- **Position swaps**: The rule assumes specific swaps (e.g., position 3 and 5).  
- **Unresolved cases**: Rules may vary for untested scenarios (e.g., K2 in BOTH_LEFT).  

Current observations and environment feedback always override this skill.