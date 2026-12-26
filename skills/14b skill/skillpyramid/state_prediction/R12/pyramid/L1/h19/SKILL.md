---
name: state-prediction-r12-h19
description: |
  **Skill:**
---

**Skill:**

- **K1 (AB):**  
  - *When AB is disconnected (no direct track), add AB.* (Observed in H19 step 1).  
  - *When AB is direct, remove a track connected to A or B.* (e.g., removed BE in H19 step 3).  

- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on pre-press relationship]

- **K3 (BE):**  
  - *When BE is disconnected, toggle BD (add/remove).* (Observed in H19 steps 5 and 7).  
  - *When BE is direct, add AD.* (Observed in H19 step 2).  

**Unresolved Cases:**  
- K1's effect when AB is direct (step 3) may depend on other factors (e.g., track connected to A/B).  
- K2's inconsistent behavior in step 4 (removing AC instead of CD) requires further testing.
