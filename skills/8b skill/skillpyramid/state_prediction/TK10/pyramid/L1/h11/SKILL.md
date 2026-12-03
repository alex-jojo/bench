---
name: state-prediction-tk10-h11
description: |
  Skill: Valve Effect Rules Based on Comparison (reused from tank-comparison-adjustment)
---

### Skill: Valve Effect Rules Based on Comparison (reused from tank-comparison-adjustment)

**Purpose**  
Apply valve-specific adjustments to tank levels based on comparisons between connected tanks (V1: A-B, V2: B-C, V3: C-D) using a shared adjustment mechanism.

**When to Use**  
When a valve is opened, determine the comparison type (HIGH, EQUAL, LOW) between its connected tanks and apply adjustments via the shared tank-comparison-adjustment skill.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Determine Comparison**: Compare the left and right tanks connected by the valve (V1: A-B, V2: B-C, V3: C-D) to identify HIGH, EQUAL, or LOW.  
2. **Apply Adjustment**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: comparison-based adjustments]
   ```  
3. **Simultaneous Changes**: Apply all adjustments at once. If any tank's level drops below zero, set it to zero.  

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the shared tank-comparison-adjustment rules.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.
