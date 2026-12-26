---
name: state-prediction-tk06-h02
description: |
  Skill: Valve Action Rules from Trajectory H02
---

### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**
- **V1 (A-B):**  
  - If **A < B (LOW)**, apply delta `[-1, 0, 0, 0]` (e.g., step 1, 3).  
  - If **A == B (EQUAL)**, apply delta `[0, -1, -1, 0]` (e.g., step 6).  

- **V2 (B-C):**  
  - If **B < C (LOW)**, apply delta `[1, 0, -1, -1]` (e.g., step 4).  

- **V3 (C-D):**  
  - If **C == D (EQUAL)**, apply delta `[1, 0, 0, 0]` (e.g., step 2, 5).  

**Applicability:**  
These rules apply when the valve is opened **exactly once** and the comparison case matches the observed conditions in trajectory H02.  

**Unresolved Cases:**  
- **V1:** No evidence for **HIGH** (A > B) case.  
- **V2:** No evidence for **HIGH** (B > C) or **EQUAL** (B == C) cases.  
- **V3:** No evidence for **HIGH** (C > D) or **LOW** (C < D) cases.  

**Observations from H02:**  
- Confirmed deltas for **V1 (LOW/EQUAL)**, **V2 (LOW)**, and **V3 (EQUAL)**.  
- No conflicting evidence found for the tested cases.  

**Note:** These rules are **specific to the observed trajectory**. Other scenarios (e.g., V1 HIGH) require further testing to confirm.
