---
name: state-prediction-tk02-h04
description: |
  Skill: Valve Action Rules Based on Tank Comparisons
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.  
     *Example:* Step 2: `[1,7,8,7]` → `[2,7,8,7]` (A=1 < B=7 → A+1).

2. **Valve V2 (B and C):**
   - **LOW (B < C):** B increases by 1, C remains unchanged.  
     *Example:* Step 3: `[2,7,8,7]` → `[2,8,8,7]` (B=7 < C=8 → B+1).

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** C increases by 1, D remains unchanged.  
     *Example:* Step 1: `[2,8,7,7]` → `[1,7,8,7]` (C=7 = D=7 → C+1).  
   - **LOW (C < D):** C decreases by 1, D remains unchanged.  
     *Example:* Step 8: `[1,9,9,10]` → `[0,9,8,10]` (C=9 < D=10 → C-1).

**Unresolved Cases:**
- **V1 (EQUAL or HIGH):** No data exists for A = B or A > B.  
- **V2 (EQUAL or HIGH):** No data exists for B = C or B > C.  
- **V3 (HIGH):** No data exists for C > D.  

**Observations:**
- The trajectory confirms rules for **LOW** (V1, V2, V3) and **EQUAL** (V3).  
- **HIGH** cases for all valves remain untested, as no steps in the trajectory involve such comparisons.  
- All changes are applied simultaneously, and tank levels are clamped to zero if negative.  

**Applicability:**  
These rules apply only to the observed comparisons in the given trajectory. Untested scenarios (e.g., HIGH comparisons) may behave differently, but no evidence is provided to rule out alternative explanations.
