---
name: state-prediction-tk03-h01
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H01:**
- **V2 (B-C comparison):**
  - **EQUAL (B = C):** A decreases by 1, C decreases by 1 (e.g., step 1: [8,8,8,7] → [7,8,7,7]).
  - **HIGH (B > C):** D increases by 1 (e.g., step 3: [6,8,6,7] → [6,8,6,8]).

- **V3 (C-D comparison):**
  - **EQUAL (C = D):** A decreases by 1, C decreases by 1 (e.g., step 2: [7,8,7,7] → [6,8,6,7]).
  - **LOW (C < D):** A decreases by 1, B increases by 1, C increases by 1 (e.g., step 4: [6,8,6,8] → [5,9,7,8]).

- **V1 (A-B comparison):**
  - **LOW (A < B):** B increases by 1, D decreases by 1 (e.g., step 5: [5,9,7,8] → [5,10,7,7]).

**Untested Possibilities:**
- **V2 (B-C comparison):** Effects for **LOW (B < C)** are untested.
- **V1 (A-B comparison):** Effects for **HIGH (A > B)** or **EQUAL (A = B)** are untested.
- **V3 (C-D comparison):** Effects for **HIGH (C > D)** are untested.

**Evidence-Based Constraints:**
- The observed changes align with the valve's assigned tanks and comparison states. For example, V2's effect on D during HIGH (B > C) and V3's effect on B during LOW (C < D) are consistent with the valve's role in balancing levels.
- Cases not observed (e.g., V2 LOW) cannot be ruled out due to limited data.

**Conclusion:**  
This skill captures the confirmed valve behavior for the tested comparison states in H01. Future actions should validate untested scenarios (e.g., V2 LOW, V1 HIGH/EQUAL, V3 HIGH) to refine the rules further.
