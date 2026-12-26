---
name: state-prediction-tk07-h08
description: |
  Infers valve effects using standardized comparison-based adjustments from a shared atomic skill
---

### Skill: Valve Effect Inference Based on Tank Comparison  

[reuse skill: valve-adjustment-based-on-comparison | when: valve comparison adjustment | provides: tank level changes]

**Applicability:**  
- The rules apply to the **comparison between the two tanks assigned to the valve**.  
- Changes occur **simultaneously** for all tanks affected by the valve.  
- If a resulting tank level is below zero, it is set to zero.  

**Unresolved Cases:**  
- **EQUAL comparisons** for V1, V2, and V3 are untested (no evidence in the provided trajectory).  
- **LOW comparisons** for V2 and V3 (e.g., B < C or C < D) are untested.  
- **HIGH comparisons** for V1 and V3 (e.g., A > B or C > D) are untested.  

**Evidence from Trajectory (H08):**  
- **V3 (C and D):**  
  - **EQUAL** (C = D = 3): C increased by 1 (from 3 to 4).  
- **V2 (B and C):**  
  - **HIGH** (B = 10 > C = 3): C decreased by 1 (from 3 to 2).  
- **V1 (A and B):**  
  - **LOW** (A = 8 < B = 11): B decreased by 1 (from 11 to 10).  

**Workflow:**  
1. **Determine comparison**: Analyze the current levels [A, B, C, D] to identify the comparison state (HIGH, EQUAL, LOW) between the two tanks connected to the specified valve (V1, V2, or V3).  
2. **Invoke adjustment logic**: Pass the current levels, valve, and comparison result to the shared skill `valve-adjustment-based-on-comparison` to calculate the new tank levels.  
3. **Return results**: Output the adjusted [A, B, C, D] from the shared skill's computation.  

**Verification:**  
- Confirm the comparison result matches the valve's connected tanks.  
- Ensure the shared skill's output is used directly without reimplementation.  

**Constraints / Guardrails:**  
- Only the specified valve is active; others remain unchanged.  
- Zero-clamping is enforced via the shared skill's workflow.  
- Comparison results must be HIGH, EQUAL, or LOW.
