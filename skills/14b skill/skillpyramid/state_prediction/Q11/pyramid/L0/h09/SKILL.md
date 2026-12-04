---
name: state-prediction-q11-h09
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Supported Rules:**

- **K2 (G):**  
  - *BOTH_LEFT:* Move both green cards to positions 2 and 3, and bring the last card (position 6) to the front (position 1).  
    *(Observed in step 4 of H09: G2 and G79 in positions 1–2 → moved to 2–3, R22 moved from 6 → 1.)*  
  - *BOTH_RIGHT:* Move the first green card to position 3 (left half), the second to position 5 (right half), and bring the first card (position 1) to position 6.  
    *(Observed in step 1 of H09: G79 and G2 in positions 4–6 → moved to 3–5, R66 moved from 1 → 6.)*  

- **K3 (B):**  
  - *SPLIT:* Move the right blue card to position 3 (left half).  
    *(Observed in step 2 of H09: B37 in position 4 → moved to 3.)*  
  - *BOTH_LEFT:* Move the left blue card to position 4 (right half).  
    *(Observed in step 3 of H09: B8 in position 1 → moved to 4.)*  
  - *BOTH_RIGHT:* Move the right blue card to position 6 (end of queue).  
    *(Observed in step 6 of H09: B8 in position 5 → moved to 6.)*  

**Unresolved Cases:**  
- **K1 (R):**  
  - *SPLIT:* Moves the first non-red card to the front (observed in step 5 of H09: G79 moved from 3 → 1).  
  - *BOTH_LEFT:* No consistent pattern. In step 7 of H09, pressing K1 when both red cards were in the left half caused unrelated blue card movements (B37 → 6, B8 → 5). This may indicate a different rule or an untested case.  

**Untested Possibilities:**  
- **K1 (R):** The effect of pressing K1 when both red cards are in the right half (BOTH_RIGHT) is untested in this trajectory.  

**Applicability:**  
- The rules for K2 and K3 are strongly supported by observations. K1’s rules are partially supported but require further testing for completeness.
