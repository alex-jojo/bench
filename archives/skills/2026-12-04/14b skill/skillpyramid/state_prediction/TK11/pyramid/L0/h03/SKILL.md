---
name: state-prediction-tk11-h03
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

### Skill: Valve Effects Based on Tank Comparisons

**Observed Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** A increases by 1, B decreases by 1, D increases by 1.  
    *Evidence from steps 3, 5, 7 of trajectory H03.*  
  - **EQUAL (A = B):** A decreases by 1, B increases by 1, D remains unchanged.  
    *Evidence from steps 4, 6 of trajectory H03.*  
- **V2 (B-C):**
  - **HIGH (B > C):** D decreases by 1.  
    *Evidence from steps 1, 2 of trajectory H03.*  

**Untested Possibilities:**
- **V1 (A-B):** Effects when A is HIGH (A > B) are untested.  
- **V2 (B-C):** Effects when B is EQUAL or LOW (B ≤ C) are untested.  

**Unresolved Cases:**  
No evidence rules out alternative explanations for untested scenarios. This skill applies to the observed conditions in trajectory H03 but cannot generalize beyond them.
