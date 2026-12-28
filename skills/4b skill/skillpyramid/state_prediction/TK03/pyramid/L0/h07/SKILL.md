---
name: state-prediction-tk03-h07
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory establishes the following rules for valve operations based on comparison cases:

1. **V1 (A/B):**  
   - **HIGH** (A > B): Δ = `[+1, 0, 0, 0]` (A increases by 1).  
   - **EQUAL/LOW**: No data in the trajectory; untested.

2. **V2 (B/C):**  
   - **EQUAL** (B = C): Δ = `[-1, 0, -1, 0]` (A decreases by 1, C decreases by 1).  
   - **HIGH** (B > C): Δ = `[0, 0, 0, +1]` (D increases by 1).  
   - **LOW** (B < C): No data; untested.

3. **V3 (C/D):**  
   - **HIGH** (C > D): Δ = `[0, 0, -1, 0]` (C decreases by 1).  
   - **EQUAL/LOW**: No data; untested.

**Unverified Cases:**  
- V1 in EQUAL/LOW, V2 in LOW, V3 in EQUAL/LOW.  
- These cases cannot be inferred from the provided trajectory and may have different delta vectors.  

**Key Evidence:**  
- Trajectory ID "H07" confirms V1 in HIGH, V2 in EQUAL/HIGH, and V3 in HIGH with the above deltas.  
- All changes are applied simultaneously, and tank levels are clamped to zero if negative.  

**Conclusion:**  
The observed rules are valid for the tested cases, but untested scenarios require further data to infer.
