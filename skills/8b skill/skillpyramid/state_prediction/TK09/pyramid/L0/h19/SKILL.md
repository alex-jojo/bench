---
name: state-prediction-tk09-h19
description: |
  Skill: Valve Rule Inference from Trajectory Observations
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Δ = [0, -1, -1, 0]  
    *Example:* [1,2,4,9] → [1,1,3,9] (A stays, B↓1, C↓1, D stays).
  - **EQUAL (A == B):** Δ = [0, 0, -1, 0]  
    *Example:* [1,1,3,11] → [1,1,2,11] (A/B stay, C↓1, D stays).
- **V2 (B and C):**
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* [3,2,4,6] → [3,2,4,7] (B/C stay, D↑1).
- **V3 (C and D):**
  - **LOW (C < D):** Δ = [-1, 0, 0, +1]  
    *Example:* [3,2,4,7] → [2,2,4,8] (A↓1, B stays, C stays, D↑1).

**Unresolved Cases:**
- **V1 (HIGH A > B):** No observed data; possible Δ unknown.
- **V2 (HIGH B > C) / EQUAL (B == C):** No observed data; possible Δ unknown.
- **V3 (HIGH C > D) / EQUAL (C == D):** No observed data; possible Δ unknown.

**Key Observations:**
- Valve actions affect **all four tanks** simultaneously, not just the connected ones.  
- The same Δ vector applies to all tanks for a given valve and comparison case.  
- Negative deltas (e.g., -1) may reduce non-connected tanks (e.g., C in V1's LOW case).  

**Note:** This skill applies only to the observed cases in the trajectory. Untested scenarios (e.g., HIGH comparisons) require further validation.
