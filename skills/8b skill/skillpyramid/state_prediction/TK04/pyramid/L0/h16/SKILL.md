---
name: state-prediction-tk04-h16
description: |
  Skill: Valve Action Delta Vectors Based on Comparison Cases
---

### Skill: Valve Action Delta Vectors Based on Comparison Cases

#### **Rules and Applicability**
1. **Valve V1 (A-B):**  
   - **Comparison Case HIGH (A > B):** Apply delta `[+1, 0, -1, +1]`.  
     *Example:* If A=9 and B=5 (HIGH), A increases by 1, B remains, C decreases by 1, D increases by 1.  
   - **Comparison Case EQUAL (A = B):** Not observed in the trajectory.  
   - **Comparison Case LOW (A < B):** Not observed in the trajectory.  

2. **Valve V2 (B-C):**  
   - **Comparison Case HIGH (B > C):** Apply delta `[+1, -1, +1, 0]`.  
     *Example:* If B=8 and C=7 (HIGH), A increases by 1, B decreases by 1, C increases by 1, D remains.  
   - **Comparison Case EQUAL (B = C):** Not observed in the trajectory.  
   - **Comparison Case LOW (B < C):** Not observed in the trajectory.  

3. **Valve V3 (C-D):**  
   - **Comparison Case HIGH (C > D):** Apply delta `[0, -1, 0, +1]`.  
     *Example:* If C=8 and D=5 (HIGH), B decreases by 1, D increases by 1.  
   - **Comparison Case EQUAL (C = D):** Not observed in the trajectory.  
   - **Comparison Case LOW (C < D):** Not observed in the trajectory.  

#### **Observations and Evidence**
- **Trajectory H16** provides deltas for HIGH cases for all three valves.  
  - **V2 (HIGH):** [1, -1, 1, 0] (Step 1).  
  - **V3 (HIGH):** [0, -1, 0, 1] (Steps 2–3).  
  - **V1 (HIGH):** [1, 0, -1, 1] (Step 4).  
- **Unresolved Cases:** EQUAL and LOW comparisons for all valves lack observed examples.  
- **Constraints:** All deltas are applied simultaneously to all four tanks, with levels clamped to zero if negative.  

#### **Untested Possibilities**
- The rules for EQUAL and LOW cases for all valves remain unverified.  
- The mechanism for delta application (e.g., why V1 affects C and D) is not fully explained by the given data.  

#### **Citations**
- **Trajectory H16** (Steps 1–4) establishes the HIGH-case deltas for V1, V2, and V3.  
- **No evidence** exists for other comparison cases or valve interactions beyond the observed HIGH cases.  

This skill is limited to the observed HIGH-case deltas and assumes the same rules apply to other cases, which may not always hold.
