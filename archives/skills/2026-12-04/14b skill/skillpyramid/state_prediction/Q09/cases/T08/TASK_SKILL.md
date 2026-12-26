# Predict Queue After Key Press  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing a key (K1/K2/K3) based on the inspection color's position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) and known rearrangement rules for the Q09 instance.  

## Possible Strategies  
1. Identify the two cards of the inspection color in the queue.  
2. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
3. Apply the Q09-specific rule for the detected configuration and key.  
4. Compute the new queue state based on the rearrangement logic.  

## Retrieved Lessons  
- **swap-cards-across-halves-based-on-color-position**: Provides the core mechanism for repositioning cards based on their spatial configuration.  
- **state-prediction-q09-h06**: Demonstrates that for K3 (G) in SPLIT case, the rule is to reunite the green cards in the left half.  
- **state-prediction-q09-h13**: Shows that for K3 (G) in SPLIT case, the rule may involve moving the left green card to the right half.  

## Execution Checklist  
1. **Identify Target Cards**: Locate both green cards (G13 and G84) in the current queue: `[B73, R94, G13, B22, R84, G84]`.  
2. **Determine Position Case**:  
   - G13 is in position 3 (left half), G84 is in position 6 (right half) → **SPLIT**.  
3. **Apply Rule for K3 (G) SPLIT Case**:  
   - Based on **state-prediction-q09-h06**, reunite green cards in the left half.  
   - Move G84 (pos 6) to the left half, swapping with G13 (pos 3) and B22 (pos 4).  
4. **Compute New Queue**:  
   - After swapping, G84 moves to position 3, G13 moves to position 4, and B22 moves to position 6.  
   - New queue: `[B73, R94, G84, G13, R84, B22]`.  

## Cautions  
- The exact rearrangement rule for K3 (G) SPLIT may vary between instances. Use the most recent evidence (e.g., **state-prediction-q09-h06**) when unambiguous.  
- Avoid assumptions for untested cases (e.g., K3 SPLIT with greens in different positions).  
- Always validate against the current observation and environment feedback.  

Current observations and environment feedback always override this skill.