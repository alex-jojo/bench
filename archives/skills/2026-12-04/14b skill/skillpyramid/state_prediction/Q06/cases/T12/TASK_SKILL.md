# Predict Queue After Key Press  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue configuration after pressing a key (K1, K2, or K3) based on the color distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color.  

## Possible Strategies  
1. Identify the inspected color based on the key (K1 → G, K2 → B, K3 → R).  
2. Determine the distribution of the two cards of the inspected color.  
3. Apply the key-specific transformation rule for the identified distribution.  

## Retrieved Lessons  
- **color-distribution-based-rearrangement**: Provides the foundation for applying position-specific transformations based on color distribution.  
- **state-prediction-q06-h15**: Confirms that for K3 (R) in the **BOTH_RIGHT** case, the two red cards in positions 4–6 are transformed by moving the left red card in the right half to position 5 and the right red card to position 6, with the card originally in position 6 moving to position 4.  

## Execution Checklist  
1. **Identify the inspected color**:  
   - K3 → Red (R).  

2. **Locate the two red cards in the current queue**:  
   - Current queue: `[B36, B89, G60, R2, R82, G73]`  
   - Red cards: R2 (position 4), R82 (position 5) → **BOTH_RIGHT** (positions 4–6).  

3. **Apply the key-specific transformation for K3/BOTH_RIGHT**:  
   - Move the left red card (position 4: R2) to position 5.  
   - Move the right red card (position 5: R82) to position 6.  
   - Move the card originally in position 6 (G73) to position 4.  

4. **Resulting queue**:  
   `[B36, B89, G60, G73, R2, R82]`  

## Cautions  
- This rule is derived from observed behavior in state-prediction-q06-h15 and may not generalize to untested configurations.  
- Avoid applying rules for untested cases (e.g., K3 in SPLIT or BOTH_LEFT if not explicitly documented).  
- Ensure the transformation aligns with the observed pattern: **left red in right half → position 5, right red → position 6, displaced card → position 4**.  

Current observations and environment feedback always override this skill.