# Queue Rearrangement for K1 (Split Blue Cards)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K1 when the two blue cards are in split positions (one in the left half, one in the right half).  

## Possible Strategies  
1. **Identify Blue Card Positions**: Locate the two blue cards in the current queue.  
2. **Confirm Split Configuration**: Ensure one blue card is in positions 1–3 (left half) and the other in positions 4–6 (right half).  
3. **Apply K1-SPLIT Rule**: Move the blue card from the right half to position 1, the blue card from the left half to position 2, and shift the remaining cards right.  

## Retrieved Lessons  
- **color-branch-rearrangement-strategy**: Provides the abstract framework for applying key-specific permutations based on color distribution and branch (BOTH_LEFT/SPLIT/BOTH_RIGHT).  
- **state-prediction-q02-h07**: Confirms that for K1-SPLIT, the right blue card moves to position 1, the left blue to position 2, and the rest of the queue shifts right.  
- **state-prediction-q02-h06**: Demonstrates K1-SPLIT behavior with an example where the right blue card is moved to the front, followed by the first half of the queue.  

## Execution Checklist  
1. **Verify Blue Card Positions**:  
   - Current queue: `[G42, B35, R71, R7, G2, B95]`  
   - Blue cards at positions **2 (B35)** and **6 (B95)** → **Split** configuration.  

2. **Apply K1-SPLIT Rule**:  
   - Move **B95 (position 6)** to **position 1**.  
   - Move **B35 (position 2)** to **position 2**.  
   - Shift the remaining cards (positions 1, 3, 4, 5) to the right: `[G42, R71, R7, G2]`.  

3. **Construct New Queue**:  
   - New order: `[B95, B35, G42, R71, R7, G2]`.  

## Cautions  
- **Rule Variability**: Different instances may have varying rules for K1-SPLIT (e.g., h09 vs. h07). This skill assumes the rule from h07 applies here.  
- **Unobserved Cases**: If the blue cards are in other split positions (e.g., 1 and 4), the rule might differ.  
- **Environment Feedback**: Always override this skill if the actual environment behavior contradicts the predicted outcome.  

Current observations and environment feedback always override this skill.