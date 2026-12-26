# Predict Queue After K1 Split

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (R) with a SPLIT case, considering color position constraints and rearrangement rules.

## Possible Strategies
1. **Identify Key Color**: K1 is associated with color R.  
2. **Locate Cards**: Find both R cards in the current queue.  
3. **Check Positions**: Confirm the R cards are split (one in left half, one in right half).  
4. **Apply Rearrangement Rule**: Swap the two R cards directly (SPLIT case).  
5. **Compute Result**: Output the queue after the swap.

## Retrieved Lessons
- **Key-Color Queue Rearrangement**: Rearrangement depends on color positions (BOTH_LEFT/BOTH_RIGHT/SPLIT).  
- **State-Prediction-Q04-H07**: SPLIT case swaps the two cards directly.  
- **State-Prediction-Q04-H08**: Key presses always swap the two cards of the assigned color, regardless of case.

## Execution Checklist
- **Locate R Cards**: Current queue is [G77, G73, R25, R10, B75, B38]. R cards are at positions 3 (R25) and 4 (R10).  
- **Verify SPLIT Case**: One R card in left half (position 3), one in right half (position 4).  
- **Apply Swap**: Swap R25 (position 3) and R10 (position 4).  
- **Output Result**: New queue is [G77, G73, R10, R25, B75, B38].

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.  
- Accounts for no-change scenarios where pressing K1 leaves the queue unchanged.  
- If the queue remains unchanged after a press, the action still costs a budget point.  
- The predicted result is based on observed patterns from retrieved skills, but actual outcomes may vary if rules are not fully consistent.