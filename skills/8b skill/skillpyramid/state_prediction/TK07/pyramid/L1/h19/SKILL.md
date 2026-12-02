---
name: state-prediction-tk07-h19
description: |
  Skill: Valve Effects Based on Comparison States with Reuse
---

### Skill: Valve Effects Based on Comparison States with Reuse

#### **Supported Rules**
1. **Valve V1 (A and B):**  
   - **Comparison: HIGH (A > B)**  
     - **Effect:** Delegates to `valve-adjustment-based-on-comparison` for standardized adjustments.  
   - **Comparison: EQUAL (A = B)** or **LOW (A < B)**:  
     - **Effect:** Delegates to `valve-adjustment-based-on-comparison` for standardized adjustments.  

2. **Valve V2 (B and C):**  
   - **Comparison: HIGH (B > C)**, **EQUAL (B = C)**, or **LOW (B < C)**:  
     - **Effect:** Delegates to `valve-adjustment-based-on-comparison` for standardized adjustments.  

3. **Valve V3 (C and D):**  
   - **Comparison: HIGH (C > D)**, **EQUAL (C = D)**, or **LOW (C < D)**:  
     - **Effect:** Delegates to `valve-adjustment-based-on-comparison` for standardized adjustments.  

#### **Workflow**
1. **Determine comparison state**: Compare the connected tanks for the specified valve (V1, V2, or V3).  
2. **Apply valve adjustment**:  
   ```text
   [reuse skill: valve-adjustment-based-on-comparison | when: comparison state is known | provides: four-tank adjustments]
   ```  
   Use the `valve-adjustment-based-on-comparison` skill to compute the resulting tank levels based on the comparison and valve.  
3. **Return new levels**: Output the adjusted [A, B, C, D] after applying the changes.  

#### **Verification**
- Confirm the comparison result matches the valve's connected tanks.  
- Ensure the `valve-adjustment-based-on-comparison` skill is used for all adjustments.  
- Validate that no tank level is below zero.  

#### **Constraints / Guardrails**
- Only the specified valve is active; others remain unchanged.  
- Zero-clamping is enforced via the shared skill.  
- Comparison results must be HIGH, EQUAL, or LOW.
