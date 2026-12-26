---
name: state-prediction-tk10-h01
description: |
  Delegate valve adjustment logic to the shared tank comparison and adjustment skill, ensuring standardized comparison and adjustment rules for V1, V2, V3
---

### Skill: Valve Adjustment via Shared Logic

**Purpose**  
Delegate valve adjustment logic to the shared tank comparison and adjustment skill, ensuring standardized comparison and adjustment rules for V1, V2, V3.

**When to Use**  
When a valve is opened, determine the comparison type between connected tanks and apply adjustments using the shared tank comparison logic.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Reuse Shared Logic**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: comparison and adjustment]
   ```  
   - The shared skill handles comparison determination and valve-specific adjustments.  
   - All changes are applied simultaneously with clamping to zero if necessary.  

**Verification**  
- Confirm the shared skill's output matches expected adjustments for the valve type.  
- Validate that all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.
