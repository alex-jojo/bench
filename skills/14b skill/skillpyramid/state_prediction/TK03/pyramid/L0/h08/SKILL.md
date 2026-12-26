---
name: state-prediction-tk03-h08
description: |
  Skill: Valve Effect Rules from Trajectory H08
---

### Skill: Valve Effect Rules from Trajectory H08

**Supported Rules:**
1. **V1 (A & B):**  
   - **If A > B (HIGH):** Apply delta `[+1, 0, 0, 0]` (e.g., step 3 and 5: A increases by 1, others unchanged).  
   - *Untested cases:* A < B (LOW) or A = B (EQUAL).  

2. **V2 (B & C):**  
   - **If B > C (HIGH):** Apply delta `[0, 0, 0, +1]` (e.g., step 4 and 7: D increases by 1, others unchanged).  
   - *Untested cases:* B < C (LOW) or B = C (EQUAL).  

3. **V3 (C & D):**  
   - **If C < D (LOW):** Apply delta `[-1, +1, +1, 0]` (e.g., step 1 and 6: A decreases, B/C increase, D unchanged).  
   - **If C = D (EQUAL):** Apply delta `[-1, 0, -1, 0]` (e.g., step 2: A decreases, C decreases, others unchanged).  
   - *Untested case:* C > D (HIGH).  

**Observations:**  
- Trajectory H08 confirms deltas for V1 (HIGH), V2 (HIGH), and V3 (LOW/EQUAL).  
- Other comparison cases (e.g., V1 LOW, V2 EQUAL) are **untested** and remain possible.  
- No contradictions in the observed rules.  

**Unresolved Cases:**  
- No evidence rules out alternative deltas for untested comparison cases.  
- Example: V3’s HIGH case (C > D) is not observed, so its delta is unknown.
