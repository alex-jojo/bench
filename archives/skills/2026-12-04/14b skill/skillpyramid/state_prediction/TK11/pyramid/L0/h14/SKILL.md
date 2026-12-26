---
name: state-prediction-tk11-h14
description: |
  Provisional Skill for Valve Operations
---

### Provisional Skill for Valve Operations

**Observed Rules (Established by Trajectory H14):**

1. **V1 (A-B Valve):**  
   - *When A > B (HIGH):*  
     - **A:** 0  
     - **B:** +1  
     - **C:** 0  
     - **D:** 0  
   - *Untested Cases:* A == B (EQUAL) or A < B (LOW).

2. **V2 (B-C Valve):**  
   - *When B == C (EQUAL):*  
     - **A:** +1  
     - **B:** -1  
     - **C:** 0  
     - **D:** +1  
   - *When B < C (LOW):*  
     - **A:** 0  
     - **B:** -1  
     - **C:** 0  
     - **D:** +1  
   - *When B > C (HIGH):*  
     - **A:** 0  
     - **B:** 0  
     - **C:** 0  
     - **D:** -1  

3. **V3 (C-D Valve):**  
   - *No observations; all cases untested.*

**Unresolved Cases:**  
- V1's behavior when A == B or A < B.  
- V3's behavior for all comparison states (C vs. D).  

**Evidence from H14:**  
- V1's HIGH case (A > B) consistently increases B by 1.  
- V2's changes align with observed transitions for EQUAL, LOW, and HIGH comparisons.  
- The goal [7,5,4,8] was not reached due to insufficient budget or untested rules (e.g., V3).  

**Application:**  
Use established V1 and V2 rules for known comparisons. Avoid assumptions about untested cases (e.g., V1 EQUAL/LOW, V3).
