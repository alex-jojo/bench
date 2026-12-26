---
name: state-prediction-q10-h01
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Key Rearrangement Rules (Observed from Trajectory H01):**

1. **K2 (Blue):**  
   - **SPLIT** (one blue card in left half, one in right):  
     - Move the **left blue card** to position **2** and the **right blue card** to position **5** (e.g., step 1: B3 from position 3 → 2, B56 from 6 → 5).  
     - In step 5, this rule was **not applied** (B3 from 2 → 6, B56 from 4 → 3), suggesting **alternative behavior** or untested cases.  

2. **K1 (Green):**  
   - **BOTH_RIGHT** (both green cards in right half):  
     - Move the **left green card** (in position 4) to position **5** and the **right green card** (position 6) to position **6** (step 2: G33 from 4 → 5, G55 remains in 6).  

3. **K3 (Red):**  
   - **BOTH_LEFT** (both red cards in left half):  
     - Move the **first red card** (position 1) to position **6** and the **second red card** (position 3) to position **2** (step 3: R6 from 1 → 6, R66 from 3 → 2).  
   - **SPLIT** (one red in left half, one in right):  
     - Move the **left red card** (position 2) to position **3** (step 4: R66 from 2 → 3).  

**Unresolved Cases:**  
- K2's SPLIT behavior in step 5 (B3 from 2 → 6, B56 from 4 → 3) **contradicts** the rule observed in step 1. This suggests **inconsistent behavior** or untested scenarios for K2 under SPLIT.  
- No evidence for K1/BOTH_LEFT or K3/BOTH_RIGHT rules.  

**Applicability:**  
Use the above rules for confirmed cases. Avoid assuming universal rules (e.g., K2/SPLIT) without further evidence.  

**Trajectory Support:**  
- H01 steps 1–5 confirm K1 (BOTH_RIGHT), K3 (BOTH_LEFT, SPLIT).  
- H01 step 5 highlights ambiguity in K2/SPLIT.  

**Action:**  
Apply the above rules when their conditions are met. If uncertain, prioritize tested branches (e.g., K1/BOTH_RIGHT, K3/BOTH_LEFT).
