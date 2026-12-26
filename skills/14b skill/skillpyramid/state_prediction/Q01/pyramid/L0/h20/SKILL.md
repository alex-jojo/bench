---
name: state-prediction-q01-h20
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**  
  - **BOTH_LEFT:** Swap the two R cards.  
    *(Observed in step 5: R43 and R47 in positions 1–3 → swapped to [R47, R43].)*  
  - **SPLIT:** Move the right R card to the front.  
    *(Observed in steps 3–4: R cards in positions 3–4 → R47 moved to front.)*  
  - **BOTH_RIGHT:** *Unresolved* (no evidence in this trajectory).  

- **K2 (B):**  
  - **BOTH_RIGHT:** Move the leftmost B in the right half to the front.  
    *(Observed in step 1: B90 (pos 4) moved to front.)*  
  - **SPLIT/BOTH_LEFT:** *Unresolved* (no evidence in this trajectory).  

- **K3 (G):**  
  - **SPLIT:** Move the right G card to the end.  
    *(Observed in step 2: G65 (pos 4) moved to end.)*  
  - **BOTH_RIGHT:** Swap the two G cards.  
    *(Observed in step 6: G42 and G65 swapped when both in positions 4–6.)*  
  - **BOTH_LEFT:** *Unresolved* (no evidence in this trajectory).  

**Unresolved Cases:**  
- K1’s action for **BOTH_RIGHT** (e.g., if both R cards are in positions 4–6).  
- K2’s actions for **SPLIT** or **BOTH_LEFT** (e.g., if B cards are split or both in 1–3).  
- K3’s action for **BOTH_LEFT** (e.g., if both G cards are in 1–3).  

**Trajectory Evidence:**  
- Trajectory H20 confirms rules for K1 (BOTH_LEFT/SPLIT), K2 (BOTH_RIGHT), and K3 (SPLIT/BOTH_RIGHT).  
- Failed episodes or other trajectories would be needed to resolve unresolved cases.  

**Applicability:**  
- Use the supported rules for the observed branches.  
- For unresolved cases, avoid assumptions and treat as unknown.
