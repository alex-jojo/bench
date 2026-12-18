---
name: state-prediction-tk01-h01
description: |
  Skill: Valve Rule Inference from Observed Trajectories
---

### Skill: Valve Rule Inference from Observed Trajectories

**Supported Rules:**
- **V1 (A & B):**  
  - **HIGH (A > B):** Δ = [1, 0, 1, 0]  
    *Example:* Trajectory H01 step 1 (A=8 > B=4 → A+1, B+0, C+1, D+0).  
  - **EQUAL (A = B):** Untested.  
  - **LOW (A < B):** Untested.  

- **V2 (B & C):**  
  - **HIGH (B > C):** Δ = [0, 1, 0, 1]  
    *Example:* Trajectory H01 step 2 (B=4 > C=3 → B+1, C+0, D+1).  
  - **EQUAL (B = C):** Untested.  
  - **LOW (B < C):** Untested.  

- **V3 (C & D):**  
  - **LOW (C < D):** Δ = [-1, 0, -1, 1]  
    *Example:* Trajectory H01 step 3 (C=3 < D=4 → C-1, D+1).  
  - **HIGH (C > D):** Untested.  
  - **EQUAL (C = D):** Untested.  

**Applicability:**  
- Rules apply only to the tested comparison cases.  
- Unresolved cases (e.g., V1 LOW, V2 EQUAL) cannot be inferred from this trajectory.  
- All changes are applied simultaneously to all four tanks, even if the valve affects only two.  

**Observations:**  
- The trajectory confirms that the delta vector is consistent for the tested cases.  
- The rule for **V3 LOW** (C < D) results in C and D changing by -1 and +1, respectively, while A and B remain unchanged.  
- No evidence exists to rule out alternative delta vectors for untested cases.  

**Unresolved Cases:**  
- **V1 EQUAL/LOW, V2 EQUAL/LOW, V3 EQUAL/HIGH** remain untested and could have different delta vectors.  
- Future tasks must validate these cases with additional trajectories.  

**Citation:**  
- Trajectory H01 provides evidence for V1 HIGH, V2 HIGH, and V3 LOW.  
- Other cases require further experimentation.
