---
name: state-prediction-q02-h14
description: |
  **Skill Output:**
---

**Skill Output:**

**Provisional Skill:**
Pressing a key swaps the two cards of its inspected color if they are split (one in each half). If both cards are in the same half, they are moved to that half. Key-specific rules apply:  
- **K1 (B):** Swaps split B cards.  
- **K2 (G):** Moves both G cards to the left if they are in the right half.  
- **K3 (R):** Moves both R cards to the left if they are in the left half.  

**Supported Rules:**  
1. **Split Case:** When both cards of the inspected color are in different halves, they are swapped.  
   - Example: Step 2 (K1, B cards at 3 and 5 → swapped to 4 and 5).  
   - Example: Step 3 (K1, B cards at 3 and 4 → no change, as they are already in correct positions).  

2. **Same-Half Case:** When both cards are in the same half, they are moved to that half.  
   - Example: Step 1 (K2, G cards at 5 and 6 → moved to 1 and 6).  
   - Example: Step 5 (K3, R cards at 1 and 3 → moved to 1 and 2).  

**Unresolved Cases:**  
- **K2 (G):** When split, the rule is inconsistent (Step 4: G cards at 2 and 5 → no change). This could be due to a different rule or a special case not covered by the above.  
- **K1 (B):** In Step 3, split B cards (positions 3 and 4) remain unchanged, suggesting the rule might depend on their relative positions or other factors not captured in the trajectory.  

**Evidence from Trajectories:**  
- **H14:**  
  - **Step 1 (K2):** G cards (5,6) → moved to (1,6).  
  - **Step 2 (K1):** B cards (3,5) → swapped to (4,5).  
  - **Step 4 (K2):** G cards (2,5) → no change.  
  - **Step 5 (K3):** R cards (1,3) → moved to (1,2).  

**Conclusion:**  
The skill is validated by the observed swaps and movements of cards under the given rules. However, inconsistencies in K2's behavior when split (Step 4) and K1's invariance in Step 3 suggest further investigation is needed for edge cases.
