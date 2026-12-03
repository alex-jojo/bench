---
name: state-prediction-tk10-h14
description: |
  Skill that delegates valve adjustment logic to the tank-comparison-adjustment skill for standardized comparison and adjustment handling
---

### Skill: Valve Effects Based on Comparison

**Purpose**  
Determine and apply tank level adjustments when a valve is opened by delegating comparison and adjustment logic to a reusable shared skill.

**When to Use**  
When a valve (V1, V2, or V3) is opened, compare connected tanks and apply adjustments based on predefined rules. This skill delegates comparison logic to a reusable shared skill.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Determine Comparison**: Compare the two tanks connected by the valve (V1: A-B, V2: B-C, V3: C-D) to identify HIGH, EQUAL, or LOW.  
2. **Apply Adjustment**: Delegate adjustment logic to the shared tank-comparison-adjustment skill.  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: level adjustments]
   ```  
3. **Simultaneous Changes**: All adjustments occur at once, with levels clamped to zero if negative.  

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the shared skill's rules for the valve and comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.
