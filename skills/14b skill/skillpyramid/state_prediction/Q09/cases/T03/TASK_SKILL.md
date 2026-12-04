# Predict Queue After Key Press  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue configuration after pressing a key (K1, K2, or K3) by applying color-specific rearrangement rules based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the inspection color's cards.  

## Possible Strategies  
1. Identify the inspection color for the pressed key (K3 → G).  
2. Locate both cards of the inspection color in the current queue.  
3. Determine the spatial configuration (SPLIT: one card in positions 1–3, one in 4–6).  
4. Apply the key-specific rule for the SPLIT case (K3 → reunite green cards in the left half or move to the right half, depending on observed patterns).  

## Retrieved Lessons  
- **swap-cards-across-halves-based-on-color-position**: Provides the core mechanism for repositioning cards based on spatial configuration.  
- **state-prediction-q09-h09**: Demonstrates that for K3 (G) in SPLIT case, green cards are reunited in the left half.  
- **state-prediction-q09-h06**: Suggests that K3 (G) in SPLIT case moves both green cards to the right half.  

## Execution Checklist  
1. **Identify inspection color**: K3 → G.  
2. **Locate G cards**: G91 (position 3), G95 (position 4).  
3. **Determine spatial configuration**: SPLIT (one in left half, one in right half).  
4. **Apply rule for K3 SPLIT**:  
   - Based on **state-prediction-q09-h09**, reunite green cards in the left half.  
   - Move G95 (position 4) to position 3, displacing G91 to position 4.  
5. **Update queue**:  
   - New positions: G95 (3), G91 (4).  
   - Final queue: [R35, R41, G95, G91, B45, B89].  

## Cautions  
- Rules for untested cases (e.g., K3 SPLIT with different initial positions) are unknown.  
- Prioritize observed patterns (e.g., **state-prediction-q09-h09** over conflicting suggestions in **state-prediction-q09-h06**).  
- Card IDs remain constant; only positions change.  

Current observations and environment feedback always override this skill.