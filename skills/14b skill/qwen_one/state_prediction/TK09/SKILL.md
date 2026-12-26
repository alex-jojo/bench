

### Skill: Valve Change Rules for Water Levels

**Supported Rules:**

- **V1 (A-B):**
  - **HIGH (A > B):** `[0, -1, +1, +1]`  
    *Example: H05's step 1 (A=8, B=7 → A > B).*
  - **LOW (A < B):** `[0, -1, -1, 0]`  
    *Example: H01's step 4 (A=1, B=2 → A < B).*
  - **EQUAL (A = B):** `[0, 0, -1, 0]`  
    *Example: H07's last step (A=2, B=2 → A = B).*

- **V2 (B-C):**
  - **EQUAL (B = C):** `[-1, 0, +1, 0]`  
    *Example: H01's step 1 and H06's step 1 (B=2=C=2).*
  - **LOW (B < C):** `[0, 0, 0, +1]`  
    *Example: H07's step 3 (B=2 < C=8) and H02's step 5 (B=1 < C=10).*
  - **HIGH (B > C):**  
    *Inconsistent in data. Observed deltas include `[-1, +1, -1, +1]` (H03's step 5) and `[0, +1, -1, +1]` (H03's step 3). No clear rule. Unresolved.*

- **V3 (C-D):**
  - **HIGH (C > D):** `[0, 0, +1, 0]`  
    *Example: H06's step 1 (C=7 > D=6).*
  - **EQUAL (C = D):** `[-1, -1, +1, 0]`  
    *Example: H02's step 1 and H07's first step (C=7=D=7).*
  - **LOW (C < D):** `[-1, 0, 0, +1]`  
    *Example: H01's step 2 (C=3 < D=9) and H03's first step (C=6 < D=10).*

**Unresolved Cases:**
- **V2 (B-C) HIGH:** Inconsistent deltas across trajectories (e.g., `[-1, +1, -1, +1]` vs. `[0, +1, -1, +1]`). No definitive rule inferred.
- **V2 (B-C) EQUAL/LOW:** Rules are consistent, but HIGH remains unresolved.

**Citations:**
- V1 rules: H01 (step 4), H05 (step 1), H07 (last step).
- V2 EQUAL/LOW: H01 (step 1), H02 (step 5), H07 (step 3).
- V3 rules: H01 (step 2), H02 (step 1), H06 (step 1), H03 (step 1).