---
name: state-prediction-q05-h19
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**
- **K1 (B):**  
  - When **SPLIT** (one B card in positions 1–3, one in 4–6), swap the B cards to **positions 2 and 4** (observed in H19 step 2).  
  - When **BOTH_LEFT**, no change (observed in H19 step 4).  

- **K2 (R):**  
  - When **SPLIT** (one R card in positions 1–3, one in 4–6), swap the R cards to **positions 2 and 5** (observed in H19 step 6).  
  - When **BOTH_RIGHT**, move the leftmost R card to **position 2** (observed in H19 step 5).  

- **K3 (G):**  
  - When **BOTH_LEFT**, move the two G cards to **positions 1 and 6** (observed in H19 step 1).  
  - When **BOTH_RIGHT**, no change (observed in H19 step 3).  

**Unresolved Cases:**  
- K1’s effect when **BOTH_RIGHT** (not tested).  
- K3’s effect when **SPLIT** (not tested).  
- K2’s effect when **BOTH_LEFT** (not tested).  

**Evidence:**  
- H19 steps 2, 4, 5, 6 confirm the above rules.  
- Unobserved cases (e.g., K1 on BOTH_RIGHT) remain untested.  

**Applicability:**  
- Use K1 to resolve SPLIT B cards, K2 for SPLIT R cards, and K3 for BOTH_LEFT G cards. Avoid untested scenarios unless forced.
