---
name: state-prediction-tk03-h04
description: |
  Skill: Valve Rule Inference from Trajectory H04 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H04

**Supported Rules:**  
- **Valve V1 (A and B):**  
  - **HIGH (A > B):** Δ = [1, 0, 0, 0]  
    *Observed in steps 1–2 (A increased by 1, B unchanged).*

- **Valve V2 (B and C):**  
  - **HIGH (B > C):** Δ = [0, 0, +1, 0]  
    *Observed in steps 3–4 and 7–8 (C increased by 1, B unchanged).*

- **Valve V3 (C and D):**  
  - **LOW (C < D):** Δ = [-1, +1, +1, 0]  
    *Observed in steps 5–6 (C increased by 1, D unchanged; A and B adjusted as per vector).*

**Unresolved Cases:**  
- **Valve V1:** Rules for **EQUAL (A = B)** and **LOW (A < B)** are untested.  
- **Valve V2:** Rules for **EQUAL (B = C)** and **LOW (B < C)** are untested.  
- **Valve V3:** Rules for **HIGH (C > D)** and **EQUAL (C = D)** are untested.  

**Workflow Adjustments:**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Apply Delta Vector**:  
   ```text
   [reuse skill: valve-delta-vector-application | when: valve opened and comparison case determined | provides: four-tank delta application]
   ```  
   - This delegates delta vector retrieval and application to the shared skill, preserving trajectory-specific logic.  
4. **Validate Results**:  
   - Ensure levels do not drop below zero.  
   - Retain unresolved cases for further testing.  

**Verification**  
- Confirm delta vector application matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  
- Retains trajectory-specific logic for unresolved cases.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector, with unresolved cases preserved for further testing.
