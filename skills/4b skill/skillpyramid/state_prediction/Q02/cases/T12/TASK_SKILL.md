# Key Press Rearrangement Based on Color and Card Position 

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
1. **Identify Key and Color**: Determine the key (K2/G) and its assigned color (G).  
2. **Assess Card Positions**: Check the current positions of the two cards of the key's color (G14 at 5, G62 at 6).  
3. **Apply Rearrangement Rule**:  
   - **BOTH_RIGHT**: Swap the two G cards with the two R cards (K3's color).  
4. **Execute Action**: Perform the specified rearrangement on the queue.  
5. **Verify Outcome**: Confirm the action aligns with the key's color and positional state rules.

## Retrieved Lessons
- **Key-Press-Rearrangement-Color-Position**: Rules for swapping colors based on key and case.  
- **State-Prediction-Q02-H01**: K2 (G) swaps with R (K3) when in SPLIT or BOTH_RIGHT cases.  
- **State-Prediction-Q02-H12**: K2 (G) in BOTH_RIGHT swaps with R cards.  

## Execution Checklist
- **Check Key and Case**: K2 (G) with BOTH_RIGHT.  
- **Locate Target Color Cards**: G14 (5), G62 (6).  
- **Swap with Other Key's Color**: R cards (R41, R78) at positions 3 and 4.  
- **Rearrange Queue**:  
  - R41 → 5, R78 → 6  
  - G14 → 3, G62 → 4  
- **Final Queue**: B94, B85, G14, G62, R78, R41.  

## Cautions
- Assumes consistent color-swapping rules.  
- Unresolved cases (e.g., BOTH_RIGHT for K1/K3) may require additional validation.  
- Current observations and environment feedback always override this skill.