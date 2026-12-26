---
name: state-prediction-q09-h17
description: |
  Skill for Instance Q09 with atomic reuse for K3 Green Split
---

### Skill for Instance Q09

**Supported Rules:**

1. **K1 (R) - Split (positions 3 and 5):**  
   - Move the **left R card (position 3)** to **position 4**.  
   - The **right R card (position 5)** remains in place.  
   - *Observed in step 5 of trajectory H17.*

2. **K2 (B) - Split (positions 3 and 5):**  
   - Move the **right B card (position 5)** to **position 1**.  
   - The **left B card (position 3)** remains in place.  
   - *Observed in step 2 of trajectory H17.*

3. **K3 (G) - Split (positions 3 and 5):**  
   - [reuse skill: k3-green-split-rearrangement | when: green cards split across halves | provides: move green cards to positions 4 and 6]
   - *Observed in step 1 of trajectory H17.*

---

**Unresolved Cases:**

- **K2 (B) - BOTH_LEFT (positions 1 and 3 or 1 and 2):**  
  - In step 3 of H17, pressing K2 with B cards at positions 1 and 3 moved the second B (position 3) to position 2.  
  - In step 4 of H17, pressing K2 with B cards at positions 1 and 2 moved the second B (position 2) to position 6.  
  - **Contradiction:** The same key/branch yields inconsistent results. Further evidence is needed to resolve this ambiguity.

- **K1 (R) - BOTH_LEFT/SPLIT/BOTH_RIGHT:**  
  - Only tested in **SPLIT** (positions 3 and 5). No data for other branches.

- **K2 (B) - BOTH_RIGHT:**  
  - Not tested in this trajectory.

- **K3 (G) - BOTH_LEFT/SPLIT/BOTH_RIGHT:**  
  - Only tested in **SPLIT** (positions 3 and 5). No data for other branches.

---

**Action Plan:**  
- Prioritize **K1 (R)** and **K3 (G)** actions when cards are **split** (SPLIT branch).  
- For **K2 (B)**, use with caution when cards are **BOTH_LEFT** (inconsistent outcomes observed).  
- Avoid assuming rules for untested branches (e.g., K2 BOTH_RIGHT, K1/BOTH_LEFT).  

**Trajectory Evidence:**  
- Trajectory H17 (steps 1–5) confirms rules for K1/SPLIT, K2/SPLIT, K3/SPLIT.  
- Contradictory outcomes in K2/BOTH_LEFT (steps 3–4) indicate unresolved behavior.
