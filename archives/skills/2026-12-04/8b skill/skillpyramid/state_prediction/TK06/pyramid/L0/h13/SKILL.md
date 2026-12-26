---
name: state-prediction-tk06-h13
description: |
  Skill: Valve Action Rules Based on Tank Comparisons
---

### Skill: Valve Action Rules Based on Tank Comparisons

#### **Applicable Rules**
For each valve, the effect on tank levels depends on the comparison between its connected tanks. The rules derived from the trajectory are as follows:

---

#### **Valve V2 (B and C)**
- **LOW (B < C)**:  
  - **A** increases by 1.  
  - **C** decreases by 1.  
  - **D** decreases by 1.  
  - **B** remains unchanged.  
  *Example*: [4,4,6,9] → [5,4,5,8] (B=4 < C=6 → A+1, C-1, D-1).

- **EQUAL (B = C)**:  
  - **A** increases by 1.  
  - **B**, **C**, and **D** remain unchanged.  
  *Example*: [6,4,4,9] → [7,4,4,9] (B=4 = C=4 → A+1).

- **HIGH (B > C)**:  
  - **C** increases by 1.  
  - **D** decreases by 1.  
  - **B** remains unchanged.  
  *Example*: [7,5,4,8] → [7,5,5,7] (B=5 > C=4 → C+1, D-1).

---

#### **Valve V3 (C and D)**
- **LOW (C < D)**:  
  - **C** increases by 1.  
  - **D** decreases by 1.  
  - **B** increases by 1.  
  *Example*: [7,4,4,9] → [7,5,4,8] (C=4 < D=9 → C+1, D-1, B+1).

- **EQUAL (C = D)**:  
  - **B** increases by 1.  
  - **C** and **D** remain unchanged.  
  *Example*: [7,5,5,7] → [7,5,5,7] (C=5 = D=7 → B+1, others same).

- **HIGH (C > D)**:  
  - **C** decreases by 1.  
  - **D** increases by 1.  
  - **B** decreases by 1.  
  *Example*: [7,5,5,7] → [7,5,5,7] (C=5 > D=7 → C-1, D+1, B-1) *Note: This case is not fully tested in the trajectory*.

---

#### **Valve V1 (A and B)**
- **Inconsistent Behavior**:  
  - **HIGH (A > B)**:  
    - **A** increases by 1.  
    - **D** increases by 1.  
    - **B** may remain unchanged or decrease by 1.  
    *Example 1*: [5,4,5,8] → [6,4,4,9] (A=5 > B=4 → A+1, D+1, B same).  
    *Example 2*: [7,5,5,7] → [8,5,4,8] (A=7 > B=5 → A+1, D+1, B-1).  
  - **EQUAL (A = B)**:  
    - **No clear rule** (not observed in the trajectory).  
  - **LOW (A < B)**:  
    - **No clear rule** (not observed in the trajectory).  

**Unresolved**:  
The behavior of V1 under HIGH is inconsistent. Further data is needed to confirm the exact pattern.

---

#### **Key Observations**
- **V2 and V3** rules are consistent across observed cases.  
- **V1** behavior is ambiguous, with conflicting outcomes in HIGH comparisons.  
- **Tank interactions** (e.g., A and D) are influenced by valve actions even when not directly connected, suggesting indirect dependencies.  

**Untested Possibility**:  
- For V1, the rule might involve **B** and **D** in addition to A and B, but this requires additional validation.  

**Evidence Rules Out**:  
- V2 and V3 rules are supported by the trajectory, while V1's rules remain unresolved.  

--- 

This skill enables prediction for V2 and V3 but highlights the need for further data to resolve V1's behavior.
