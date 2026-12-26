# Queue Rearrangement for K1 (Split Blue Case)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K1 (which inspects color B) when the two blue cards are split between the left half (positions 1–3) and right half (positions 4–6).  

## Possible Strategies  
1. **Identify the branch**: Confirm the blue cards are split (one in positions 1–3, one in 4–6).  
2. **Apply K1-SPLIT rule**: Move the first element of the second half (position 4) to the front, followed by the first two elements of the first half (positions 1–2), then the remaining elements in their original order.  

## Retrieved Lessons  
- **color-branch-rearrangement-strategy**: Provides the framework for determining queue rearrangement based on key, color, and branch (BOTH_LEFT/SPLIT/BOTH_RIGHT).  
- **state-prediction-q02-h06**: Confirms that for K1-SPLIT, the first element of the second half (position 4) is moved to the front, followed by the first two elements of the first half.  

## Execution Checklist  
1. **Verify initial queue**:  
   - Current queue: `R39 G22 B3 G45 R42 B59`  
   - Blue cards are at positions 3 (B3) and 6 (B59). This confirms the **SPLIT** branch for K1.  
2. **Apply K1-SPLIT rule**:  
   - Move position 4 (G45) to the front.  
   - Follow with positions 1–2 (R39, G22).  
   - Retain the rest of the queue in order: positions 3–6 (B3, R42, B59).  
3. **Compute new queue**:  
   - New order: `[G45, R39, G22, B3, R42, B59]`  

## Cautions  
- This rule applies **only** to the K1 key and **SPLIT** branch for blue cards.  
- If the blue cards are not split (e.g., both in left/right halves), this rule does not apply.  
- Unobserved cases (e.g., K1-BOTH_RIGHT) should be treated with caution until validated.  

Current observations and environment feedback always override this skill.