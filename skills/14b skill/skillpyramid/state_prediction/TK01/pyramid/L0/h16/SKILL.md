---
name: state-prediction-tk01-h16
description: |
  Skill: Valve Action Rules from Trajectory H16
---

### Skill: Valve Action Rules from Trajectory H16

**Observed Rules:**
1. **V1 (A-B Valve):**  
   - **When A > B (HIGH):**  
     Apply delta `[+1, 0, +1, 0]` (A↑1, B=, C↑1, D=).  
     *Evidence:* Steps 1 and 3 of H16 (before: [8,5,10,9] → [9,5,11,9]; [9,4,12,8] → [10,4,13,8]).

2. **V2 (B-C Valve):**  
   - **When B < C (LOW):**  
     Apply delta `[0, -1, +1, -1]` (A=, B↓1, C↑1, D↓1).  
     *Evidence:* Steps 2 and 4 of H16 (before: [9,5,11,9] → [9,4,12,8]; [9,4,12,8] → [10,3,14,7]).

**Unresolved Cases:**  
- No data for V1 in EQUAL or LOW comparisons (A=B or A < B).  
- No data for V2 in EQUAL or HIGH comparisons (B=C or B > C).  
- No data for V3 (C-D Valve) in any comparison case.

**Applicability:**  
- The rules above apply **only** when the observed comparison cases (HIGH for V1, LOW for V2) occur.  
- Other scenarios (e.g., V1 with EQUAL or LOW, V2 with EQUAL or HIGH) remain untested and require further evidence.  

**Note:** This skill is derived from trajectory H16 and does not assume universal rules. Alternative explanations for untested cases are preserved.
