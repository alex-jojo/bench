---
name: state-prediction-tk08-h11
description: |
  Skill: Valve Action Rules from Trajectory H11
---

### Skill: Valve Action Rules from Trajectory H11

**Supported Rules:**
1. **V1 (A & B):**
   - **HIGH (A > B):** `[0, +1, 0, 0]`  
     *Observation:* In H11's first step, A=6, B=3 (HIGH) → B increased by 1, others unchanged.
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Observation:* In H11's fourth step, A=4, B=5 (LOW) → B decreased by 1, D increased by 1.

2. **V2 (B & C):**
   - **HIGH (B > C):** `[-1, +1, -1, 0]`  
     *Observation:* In H11's third step, B=4, C=2 (HIGH) → A decreased by 1, B increased by 1, C decreased by 1.

3. **V3 (C & D):**
   - **LOW (C < D):** `[-1, 0, -1, +1]`  
     *Observation:* In H11's second step, C=3, D=7 (LOW) → A decreased by 1, C decreased by 1, D increased by 1.

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., A=B, B=C, C=D) are untested in this trajectory. No evidence confirms or rules out their corresponding delta vectors.
- **V2 in LOW (B < C)** and **V3 in HIGH (C > D)** remain untested, as no steps in H11 triggered these cases.

**Applicability:**
- The rules above apply only to the observed comparison cases in H11. Other scenarios (e.g., EQUAL, unobserved comparison directions) require further testing.
