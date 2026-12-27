---
name: state-prediction-tk08-h18
description: |
  **Skill:**
---

**Skill:**  
Based on trajectory H18, the following rules are supported:  
- **V1**:  
  - **EQUAL** (A=B): [1, -1, 0, 0]  
  - **HIGH** (A>B): [0, +1, 0, 0]  
  - **LOW** (A<B): [0, -1, 0, 0]  
- **V2** (B>C): [-1, -1, 0, 0]  
- **V3** (C<D): [0, 0, 0, +2]  

These rules apply to the observed comparison cases in the trajectory. Unresolved cases include other comparison scenarios for V2 (e.g., B=C, B<D) and V3 (e.g., C=D, C>D), as well as other V1 cases not tested. The trajectory confirms consistency for the tested rules but does not rule out alternative explanations for untested cases.
