---
name: state-prediction-q04-h09
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules (Split Case):**  
- **K1 (R):** When both red cards are split (one in positions 1–3, one in 4–6), move the left red to position 6 and the right red to position 4.  
  - *Evidence:* Trajectory H09, Step 1: R35 (pos 3) → pos 6; R54 (pos 5) → pos 4.  
  - *Evidence:* Trajectory H09, Step 4: R54 (pos 3) → pos 6; R35 (pos 5) → pos 4.  

- **K3 (B):** When both blue cards are split, move the right blue to position 1 and the left blue to position 3.  
  - *Evidence:* Trajectory H09, Step 2: B49 (pos 4) → pos 1; B59 (pos 2) → pos 3.  

- **K2 (G):** When both green cards are split, move the right green to position 4 and leave the left green unchanged.  
  - *Evidence:* Trajectory H09, Step 3: G25 (pos 6) → pos 4; G99 (pos 2) remains in pos 2.  

**Unresolved Cases:**  
- **BOTH_LEFT/BOTH_RIGHT:** No evidence in this trajectory for when both cards of the inspected color are in the same half.  
- **Other Key Cases:** No evidence for non-split scenarios (e.g., K1 with both reds in positions 1–3 or 4–6).  

**Action Applicability:**  
- Apply the above rules only when the inspected color cards are split.  
- Avoid assuming these rules apply to untested cases (e.g., non-split configurations).  

**Caveats:**  
- A single trajectory cannot confirm these rules are universal; further testing is required.  
- The observed effects may vary if other configurations are encountered.  

**Trajectory Reference:**  
- Trajectory H09 (steps 1–4) demonstrates the split-case behavior for K1, K2, and K3.
