---
name: state-prediction-tk11-h11
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H11:**
1. **V1 (A-B comparison):**
   - **EQUAL (A=B):** A-1, B+1, C/D unchanged.
   - **LOW (A < B):** A+1, B-1, D+1, C unchanged.
2. **V3 (C-D comparison):**
   - **HIGH (C > D):** B-1, C-1, A/D unchanged.
3. **V2 (B-C comparison):**
   - **LOW (B < C):** B-1, D+1, A/C unchanged.

**Applicability:**  
These rules apply to the specific comparison states and valve actions observed in H11. For example, when V1 is opened and A=B, the system reduces A and increases B. When V2 is opened and B < C, it reduces B and increases D.

**Unresolved Cases:**  
- No evidence rules out alternative changes for valves in untested comparison states (e.g., V1 in HIGH, V3 in EQUAL/LOW, V2 in HIGH/EQUAL).  
- No data confirms whether these changes are consistent across different initial states or valve usages.  

**Cited Trajectory:** H11 (steps 1–4).
