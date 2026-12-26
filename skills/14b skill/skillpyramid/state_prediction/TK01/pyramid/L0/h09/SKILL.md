---
name: state-prediction-tk01-h09
description: |
  Skill: Valve Action Rules from Trajectory H09
---

### Skill: Valve Action Rules from Trajectory H09

**Observed Rules:**
- **V1 (A-B):**
  - **EQUAL (A=B):** `[0, +1, 0, 0]` (e.g., step 2: B increases by 1).
  - **LOW (A < B):** `[-1, +1, -1, 0]` (e.g., step 3: A-1, B+1, C-1).
- **V2 (B-C):**
  - **HIGH (B > C):** `[0, +1, 0, +1]` (e.g., steps 4 and 6: B+1, D+1).
- **V3 (C-D):**
  - **EQUAL (C=D):** `[0, 0, 0, +1]` (e.g., step 1: D+1).
  - **LOW (C < D):** `[0, 0, -1, +1]` (e.g., step 5: C-1, D+1).

**Untested Possibilities:**
- V1 in **HIGH (A > B)** or V2/V3 in **EQUAL/LOW** cases not observed in this trajectory.  
- No evidence for other combinations (e.g., V2 when B=C, V3 when C>D).

**Applicability:**  
These rules apply to the observed cases in trajectory H09. Unobserved scenarios (e.g., V1 HIGH) remain unconfirmed.
