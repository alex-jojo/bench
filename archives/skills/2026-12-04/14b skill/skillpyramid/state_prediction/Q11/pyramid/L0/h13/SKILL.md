---
name: state-prediction-q11-h13
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Key Behaviors Observed:**

1. **K1 (Red Inspection):**  
   - **When SPLIT (one Red in positions 1–3, one in 4–6):**  
     Move the **leftmost Red card** (in positions 1–3) to the **next position** (e.g., pos1 → pos2, pos2 → pos3).  
     - *Evidence:*  
       - Step 2: `R19` (pos1) → pos2 after K1 press.  
       - Step 4: `R19` (pos2) → pos3 after K1 press.  

2. **K2 (Green Inspection):**  
   - **When SPLIT (one Green in positions 1–3, one in 4–6):**  
     Move the **rightmost Green card** (in positions 4–6) to the **end (pos6)**.  
     - *Evidence:*  
       - Step 3: `G1` (pos5) → pos6 after K2 press.  

3. **K3 (Blue Inspection):**  
   - **When BOTH_RIGHT (both Blues in positions 4–6):**  
     Move the **rightmost Blue card** (pos6) to **pos3**.  
     - *Evidence:*  
       - Step 1: `B31` (pos6) → pos3 after K3 press.  

**Unresolved Cases:**  
- No evidence for K1/K2/K3 when their target colors are in **BOTH_LEFT** or **other cases** (e.g., K1 with BOTH_LEFT, K2 with BOTH_RIGHT).  
- The rules above are inferred from the trajectory and may not generalize to all states.  

**Applicability:**  
Use the above rules when the observed color configuration matches the tested cases. Avoid assuming behavior for untested scenarios (e.g., K1 with BOTH_LEFT).  

**Trajectory Reference:**  
- *H13* steps 1–4 confirm the rules for K3 (BOTH_RIGHT), K1 (SPLIT), and K2 (SPLIT).
