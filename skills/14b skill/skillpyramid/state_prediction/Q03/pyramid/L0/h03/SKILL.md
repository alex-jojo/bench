---
name: state-prediction-q03-h03
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K1 (inspects G):**
   - **BOTH_LEFT (G cards in positions 1–3):** Swap positions 1 and 3.  
     *(Observed in step 3: G8 in position 3 → moved to 1; R88 in 1 → moved to 3.)*
   - **BOTH_RIGHT (G cards in positions 4–6):** Swap positions 4 and 5, and 6 and 2.  
     *(Observed in step 2: G8 (4) → 3, G77 (6) → 5; B71 (2) → 6, R54 (3) → 2.)*
   - **SPLIT (G cards in both halves):** Swap positions 1 and 3.  
     *(Same as BOTH_LEFT case, but untested for other SPLIT scenarios.)*

2. **K2 (inspects R):**
   - **BOTH_LEFT (R cards in positions 1–3):** Swap positions 2 and 4, and 1 and 6.  
     *(Observed in step 4: R54 (2) → 3, R88 (3) → 4; B71 (6) → 1, G8 (1) → 2.)*
   - **BOTH_RIGHT and SPLIT:** Untested.

3. **K3 (inspects B):**
   - **BOTH_LEFT (B cards in positions 1–3):** Swap positions 3 and 5.  
     *(Observed in step 1: B77 (3) → 5, R54 (5) → 3.)*
   - **BOTH_RIGHT and SPLIT:** Untested.

**Unresolved Cases:**  
- K1's effects for SPLIT cases beyond the observed example (e.g., G in positions 2 and 5) are untested.  
- K2's effects for BOTH_RIGHT or SPLIT scenarios are untested.  
- K3's effects for BOTH_RIGHT or SPLIT scenarios are untested.

**Trajectory Evidence:**  
- **H03** confirms the above rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (BOTH_LEFT), and K3 (BOTH_LEFT).  
- Terminal reward = 1, indicating successful application of these rules to reach the goal.  

**Note:** These rules are provisional and based on a single trajectory. Alternative explanations (e.g., different swap patterns) remain possible for untested cases.
