---
name: state-prediction-tk04-h01
description: |
  Skill: Valve Action Effects from Trajectory H01
---

### Skill: Valve Action Effects from Trajectory H01

**Observed Rules:**
- **V3 (C-D):**  
  - **EQUAL (C=D):** `[0, 0, 0, +1]` (e.g., step 1: D increases by 1).  
  - **LOW (C < D):** `[+1, 0, +1, -1]` (e.g., step 5: A and C increase by 1, D decreases by 1).  
- **V2 (B-C):**  
  - **HIGH (B > C):** `[+1, -1, +1, 0]` (e.g., step 2: A and C increase by 1, B decreases by 1).  
  - **LOW (B < C):** `[0, 0, 0, +1]` (e.g., step 3: D increases by 1).  
- **V1 (A-B):**  
  - **HIGH (A > B):** `[+1, 0, -1, +1]` (e.g., step 4: A and D increase by 1, C decreases by 1).  

**Unresolved Cases:**  
- **V3 (C-D):** No evidence for **HIGH (C > D)**.  
- **V2 (B-C):** No evidence for **EQUAL (B=C)**.  
- **V1 (A-B):** No evidence for **EQUAL (A=B)** or **LOW (A < B)**.  

**Evidence Context:**  
Trajectory H01 confirms the above rules through steps 1–5. For example, step 2 (V2, HIGH) and step 3 (V2, LOW) validate distinct deltas for V2. Step 5 (V3, LOW) demonstrates a non-trivial change vector.  

**Limitations:**  
Unobserved comparison cases (e.g., V3 HIGH) remain untested. No single trajectory establishes universal rules, so alternative explanations for untested cases are preserved.
