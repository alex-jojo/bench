---
name: state-prediction-tk10-h18
description: |
  Skill: Valve Action Rules Based on Tank Comparisons with Reuse of Tank Comparison Adjustment Logic
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Applicability:**  
This skill applies to the specific instance where valves V1, V2, and V3 are connected to tanks as follows:  
- **V1** connects **A** and **B**.  
- **V2** connects **B** and **C**.  
- **V3** connects **C** and **D**.  

**Workflow:**  
1. **Determine Comparison Type**: Use the shared tank comparison adjustment logic to evaluate the comparison between connected tanks.  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve action | provides: comparison-based adjustments]
   ```  
2. **Apply Valve-Specific Rules**:  
   - **V1 (A vs B)**:  
     - **LOW (A < B)**: B decreases by 1, **D increases by 1**.  
     - **HIGH (A > B)**: B increases by 1, **D decreases by 1**.  
     - **EQUAL (A = B)**: Unobserved in trajectory.  
   - **V2 (B vs C)**:  
     - **LOW (B < C)**: B increases by 1, C decreases by 1.  
     - **HIGH (B > C)**: B decreases by 1, C increases by 1.  
     - **EQUAL (B = C)**: B decreases by 1, C remains unchanged.  
   - **V3 (C vs D)**:  
     - **HIGH (C > D)**: C decreases by 1, D remains unchanged.  
     - **LOW (C < D)**: C increases by 1, D decreases by 1.  
     - **EQUAL (C = D)**: C decreases by 1, D decreases by 1.  

**Verification:**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the valve's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails:**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output:**  
- Updated levels of all four tanks after applying the valve's adjustment.
