---
name: state-prediction-q09-h02
description: |
  Applies color-specific rearrangement rules using shared position state detection and movement logic
---

### Provisional Skill: Card Rearrangement Rules with Position State Detection

**Supported Rules:**  
1. **K1 (Red):**  
   - **BOTH_LEFT**: Move right red card to position 6.  
   - **SPLIT**: Move left red card to right half.  

2. **K2 (Blue):**  
   - **SPLIT**: Move left blue card to position 6.  

3. **K3 (Green):**  
   - **SPLIT**: No observable effect (trajectory shows no change).  

**Unresolved Cases:**  
- **K3 (Green) SPLIT**: Trajectory shows no change in step 6, but this could be due to other factors.  
- **K1 (Red) SPLIT**: Movement may depend on other cards' positions.  

**Applicability:**  
These rules apply to the observed trajectory (H02) and are consistent with recorded steps.  

**Citations:**  
- Step 1 (K2, SPLIT → move left blue to right).  
- Step 2 (K1, BOTH_LEFT → move right red to right).  
- Step 4 (K1, SPLIT → move left red to right).  
- Step 6 (K3, SPLIT → no change).  

**Note:** Assumes consistent rules for same key and case. Alternative explanations remain possible.

[reuse skill: card-position-state-and-movement | when: determining position state and applying movement rules | provides: position-based rearrangement for K1/K2/K3]

**Workflow**  
1. Identify the key (K1/K2/K3) and color (R/B/G).  
2. Use [reuse skill: card-position-state-and-movement] to detect position state (BOTH_LEFT/BOTH_RIGHT/SPLIT) and apply movement rules.  
3. Execute the movement as per the shared skill's defined patterns.  

**Verification**  
- Confirm queue state matches expected rearrangement from the shared skill's logic.  

**Constraints / Guardrails**  
- No effect if cards are already in target positions (e.g., K3 in step 4).  
- Assumes consistent rules for same key and case.
