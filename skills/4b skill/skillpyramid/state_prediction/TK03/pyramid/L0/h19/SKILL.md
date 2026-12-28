---
name: state-prediction-tk03-h19
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory, the following rules are supported:

1. **V1 (A & B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, +1, 0, -1]`  
     *Applies when A < B. Example: Before `[0,9,7,10]`, after `[0,10,7,9]`.*

2. **V2 (B & C):**  
   - **Comparison: EQUAL (B = C)** → Delta: `[-1, 0, -1, 0]`  
     *Applies when B = C. Example: Before `[3,8,8,7]`, after `[2,8,7,7]`.*  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, 0, +1]`  
     *Applies when B > C. Example: Before `[1,8,6,7]`, after `[1,8,6,8]`.*

3. **V3 (C & D):**  
   - **Comparison: EQUAL (C = D)** → Delta: `[-1, 0, -1, 0]`  
     *Applies when C = D. Example: Before `[2,8,7,7]`, after `[1,8,6,7]`.*  
   - **Comparison: LOW (C < D)** → Delta: `[-1, +1, +1, 0]`  
     *Applies when C < D. Example: Before `[1,8,6,9]`, after `[0,9,7,9]`.*

**Unresolved Cases:**  
- **V1:** No evidence for comparisons **HIGH** or **EQUAL**.  
- **V2:** No evidence for comparison **LOW**.  
- **V3:** No evidence for comparison **HIGH**.  

**Key Observations:**  
- The delta vectors are applied to all four tanks simultaneously, even when the valve controls only two tanks.  
- The rules for V2 and V3 are consistent across their tested cases, but V1’s rule for LOW is uniquely determined by the seventh step.  
- The trajectory does not provide data to confirm or refute untested cases (e.g., V2 with LOW, V3 with HIGH, or V1 with HIGH/EQUAL).  

**Trajectory ID:** H19  
**Supported Rules:** V1 (LOW), V2 (EQUAL, HIGH), V3 (EQUAL, LOW).  
**Unverified Possibilities:** Rules for untested comparisons (e.g., V1 HIGH/EQUAL, V2 LOW, V3 HIGH).
