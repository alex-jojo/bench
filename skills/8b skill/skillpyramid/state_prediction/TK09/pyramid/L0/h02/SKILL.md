---
name: state-prediction-tk09-h02
description: |
  Skill: Valve Rule Inference from Trajectory H02
---

### Skill: Valve Rule Inference from Trajectory H02

**Supported Rules:**
1. **Valve V3 (C/D):**
   - **EQUAL (C = D):** Δ = [-1, -1, +1, 0]  
     *Example:* Initial [3,2,7,7] → [2,1,8,7] (C/D = 7/7 → Δ for A/B/C/D: -1/-1/+1/0).
   - **HIGH (C > D):** Δ = [0, 0, +1, 0]  
     *Example:* [2,1,9,7] → [2,1,10,7] (C/D = 9/7 → Δ for C: +1, others unchanged).

2. **Valve V1 (A/B):**
   - **HIGH (A > B):** Δ = [0, -1, +1, +1]  
     *Example:* [2,1,10,7] → [2,0,11,8] (A/B = 2/1 → Δ for B: -1, C/D: +1/+1).

3. **Valve V2 (B/C):**
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *Example:* [2,0,12,8] → [2,0,12,9] (B/C = 0/12 → Δ for D: +1).

**Unresolved Cases:**
- **V3 (LOW C < D):** No data to determine Δ.
- **V1 (EQUAL or LOW A/B):** No data to determine Δ.
- **V2 (EQUAL or HIGH B/C):** No data to determine Δ.

**Key Observations:**
- Valve actions affect **all four tanks** simultaneously, not just connected ones.
- The delta vector depends on the **comparison case** of the valve’s connected tanks.
- The trajectory confirms that **valve V3’s EQUAL case reduces A/B and increases C**, while **HIGH case only increases C**.

**Note:** This skill applies only to the observed rules. Uncovered cases (e.g., V3 LOW, V1 EQUAL/LOW, V2 EQUAL/HIGH) remain untested and require additional data.
