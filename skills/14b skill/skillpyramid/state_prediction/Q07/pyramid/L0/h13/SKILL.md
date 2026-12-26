---
name: state-prediction-q07-h13
description: |
  Skill: Q07 Key Press Rearrangement Rules
---

### Skill: Q07 Key Press Rearrangement Rules

**Supported Rules:**
1. **K3 (G)**: When both G cards are in the right half (positions 4-6), the rearrangement rule is `[1,2,3,5,6,4]`.  
   - *Evidence*: Trajectory **H13** steps 1–2 (K3 pressed with G cards in positions 4–6 → moved to 5–6 then 4–5).  
2. **K2 (R)**: When R cards are split (one in left half, one in right half), the rearrangement rule is `[5,1,2,3,4,6]`.  
   - *Evidence*: Trajectory **H13** steps 3–4 (K2 pressed with R cards at positions 2–6 and 3–6 → swapped G22 to front and shifted R cards).

**Applicability:**  
- These rules apply to the observed branches (K3: BOTH_RIGHT, K2: SPLIT).  
- Other branches (e.g., K3 with BOTH_LEFT or SPLIT, K1 for B) are **untested** in this trajectory.  

**Unresolved Cases:**  
- No evidence for K1 (B) or other branches of K2/K3.  
- Cannot confirm if rules are universal (e.g., K3's rule might vary for other branches).  

**Goal Achievement:**  
- Trajectory **H13** reached the target queue by applying these rules, confirming their validity for the tested scenarios.
