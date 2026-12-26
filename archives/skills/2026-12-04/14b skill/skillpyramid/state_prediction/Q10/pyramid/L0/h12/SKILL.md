---
name: state-prediction-q10-h12
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_LEFT:** Pressing K1 moves both G cards one position to the right (e.g., positions 2-3 → 3-4 in step 4).  
  - **SPLIT:** Pressing K1 moves the left G card to the front (e.g., position 3 → 1 in step 5).  

- **K2 (B):**  
  - **BOTH_RIGHT:** Pressing K2 moves the first B card to the front (e.g., position 4 → 1 in step 1).  
  - **BOTH_LEFT:** Pressing K2 moves the second B card to the end (e.g., position 3 → 5 in step 6).  

**Unresolved Cases:**  
- **K3 (R):**  
  - **BOTH_RIGHT:** Pressing K3 has no observable effect on R card positions (e.g., step 3).  
  - **SPLIT:** The effect on R cards is untested; their positions remain unchanged in step 2 despite a key press.  

**Trajectory Evidence:**  
- **K1:** Steps 4 (BOTH_LEFT) and 5 (SPLIT) show consistent movement of G cards.  
- **K2:** Steps 1 (BOTH_RIGHT) and 6 (BOTH_LEFT) confirm the described behavior.  
- **K3:** Step 3 (BOTH_RIGHT) and step 2 (SPLIT) show no change in R card positions, but other card movements (e.g., B cards) are not directly tied to R rules.  

**Note:** This skill applies only to the observed conditions in trajectory H12. Untested scenarios (e.g., K3 with split R cards) remain unresolved.
