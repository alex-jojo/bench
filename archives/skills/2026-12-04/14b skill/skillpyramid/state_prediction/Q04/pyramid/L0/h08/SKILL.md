---
name: state-prediction-q04-h08
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**
- **K1 (R):**  
  - **BOTH_LEFT** (both R cards in positions 1–3):  
    - Move the B card in position 4 to the end (position 6).  
    - Swap G cards in positions 4 and 5.  
    *(Observed in steps 4 and 6 of trajectory H08.)*  

- **K2 (G):**  
  - **SPLIT** (one G in positions 1–3, one in 4–6):  
    - Swap the two G cards.  
    *(Observed in step 3 of H08, where G93 and G23 swapped positions 3 and 6.)*  

- **K3 (B):**  
  - **SPLIT** (one B in positions 1–3, one in 4–6):  
    - Swap the B card in the right half (position 4) with the G card in the right half (position 5).  
    *(Observed in step 1 of H08, where B18 and G93 swapped positions 4 and 5.)*  

**Unresolved Cases:**  
- **K1 (R):** Effects for **SPLIT** or **BOTH_RIGHT** cases are untested.  
- **K3 (B):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** cases are untested.  
- **K2 (G):** Effects for **BOTH_LEFT** or **BOTH_RIGHT** cases are untested.  

**Notes:**  
- The rules are derived from transitions in H08, where the goal was not reached.  
- The observed behavior for K1 and K3 involves indirect swaps (e.g., B and G cards) when their colors are split.  
- No evidence rules out alternative explanations for untested cases.  

**Applicability:**  
- Apply the observed rules when the key’s assigned color matches the case (BOTH_LEFT/SPLIT/BOTH_RIGHT).  
- Use trajectory H08 as a reference for consistent behavior.
