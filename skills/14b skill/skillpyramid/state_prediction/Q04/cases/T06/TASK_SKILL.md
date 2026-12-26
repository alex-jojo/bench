# Card Queue Rearrangement for K2-G-BOTH_RIGHT  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K2 (which inspects color G) when both G cards are in positions 4–6 (BOTH_RIGHT).  

## Possible Strategies  
1. **Identify G Cards**: Locate the two G cards in the current queue.  
2. **Verify Position Case**: Confirm both G cards are in positions 4–6 (BOTH_RIGHT).  
3. **Apply K2-G-BOTH_RIGHT Rule**: Move the rightmost G card to position 1, then shift all other cards right by one (last card wraps to position 6).  

## Retrieved Lessons  
- **key-color-branch-rearrangement-pattern**: Provides the framework for identifying color-key-branch permutations.  
- **state-prediction-q04-h02**: Confirms that pressing K2 with G in BOTH_RIGHT moves the rightmost G to position 1 and shifts others right.  

## Execution Checklist  
1. **Locate G Cards**: In the current queue `[B85, R37, B13, R94, G63, G62]`, identify G cards at positions 5 (G63) and 6 (G62).  
2. **Verify BOTH_RIGHT**: Confirm both G cards are in positions 4–6 (positions 5 and 6).  
3. **Apply Rule**:  
   - Move the rightmost G card (G62 at position 6) to position 1.  
   - Shift all other cards right by one:  
     - Position 1: G62  
     - Position 2: B85 (original position 1)  
     - Position 3: R37 (original position 2)  
     - Position 4: B13 (original position 3)  
     - Position 5: R94 (original position 4)  
     - Position 6: G63 (original position 5)  

## Cautions  
- This rule is derived from **state-prediction-q04-h02**, which explicitly describes the K2-G-BOTH_RIGHT behavior.  
- Avoid applying this rule if the position case is not BOTH_RIGHT (e.g., SPLIT or BOTH_LEFT).  
- If no rule exists for a specific key-branch combination, the behavior is undefined and should not be assumed.  

Current observations and environment feedback always override this skill.