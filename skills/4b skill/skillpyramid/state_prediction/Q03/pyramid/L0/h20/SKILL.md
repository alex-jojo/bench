---
name: state-prediction-q03-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
The key press rules for the instance are:  
- **K1 (G)**: When both G cards are **SPLIT** (one in each half), swap them.  
- **K2 (R)**: When both R cards are **SPLIT**, swap them.  
- **K3 (B)**: When both B cards are **SPLIT**, swap them.  

**Applicability:**  
- **SPLIT** cases (e.g., K3 in step 4, K2 in step 5) trigger a direct swap of the two cards of the inspected color.  
- **BOTH_LEFT** or **BOTH_RIGHT** cases (e.g., K3 in step 1) do not alter the queue, as the observed after state matches the before state, indicating no action (or a rule not explicitly defined in the evidence).  

**Unresolved Cases:**  
- **BOTH_LEFT** or **BOTH_RIGHT** rules are not fully tested. For example, in step 1 (K3, BOTH_RIGHT), the queue remains unchanged, suggesting either a rule not applied or an untested possibility.  

**Evidence from Trajectory H20:**  
- Steps 3, 4, and 5 confirm **SPLIT** cases involve swapping the two inspected cards.  
- Step 1 (K3, BOTH_RIGHT) shows no change, indicating a potential rule gap or alternative behavior.  

**Conclusion:**  
The confirmed rules apply to **SPLIT** cases, while **BOTH_LEFT**/**BOTH_RIGHT** remain untested. Future steps should verify whether **BOTH_LEFT**/**BOTH_RIGHT** triggers any movement (e.g., swapping with other cards or no action).
