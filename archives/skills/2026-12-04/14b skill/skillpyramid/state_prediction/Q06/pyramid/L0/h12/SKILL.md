---
name: state-prediction-q06-h12
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Observed Rules for Key Actions:**

1. **K1 (G):**  
   - **Split Case (one G in positions 1–3, one in 4–6):**  
     Swaps the right G card with the card in position 6.  
     *(Evidence: Step 1, H12: G10 (pos4) ↔ R1 (pos6).)*  

2. **K3 (R):**  
   - **Split Case (R cards in positions 3 and 4):**  
     Moves the left R (pos3) to pos4 and the right R (pos4) to pos6.  
     *(Evidence: Step 2, H12: R69 (pos3) → pos4, R1 (pos4) → pos6.)*  
   - **BOTH_RIGHT (R cards in positions 4–6):**  
     Shifts the left R in the right half to the next position (e.g., pos4 → pos5).  
     *(Evidence: Step 3, H12: R69 (pos4) → pos5; Step 4, H12: R1 (pos4) → pos5.)*  

3. **K2 (B):**  
   - **Split Case (B cards in positions 3 and 4):**  
     Moves the right B to the left of the left B (e.g., B84 (pos3), B10 (pos4) → B10 (pos3), B84 (pos2)).  
     *(Evidence: Step 5, H12: B84 (pos3) → pos2, B10 (pos4) → pos3.)*  

**Unresolved Cases:**  
- No evidence for **K1** when G cards are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K3** when R cards are **BOTH_LEFT**.  
- No evidence for **K2** when B cards are **BOTH_LEFT** or **BOTH_RIGHT**.  

**Note:** These rules are provisional and based on limited observations. Alternative explanations exist for untested scenarios.
