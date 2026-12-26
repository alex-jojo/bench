---
name: state-prediction-tk10-h08
description: |
  Skill: Valve Effects Based on Tank Comparisons using shared adjustment logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Purpose**  
Determine tank level changes when a valve opens by comparing connected tanks and applying adjustment rules via a shared mechanism.

**When to Use**  
When a valve (V1, V2, or V3) is opened, compare the connected tanks and apply adjustments using the shared tank comparison logic.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare Tanks**: Determine the comparison type (HIGH, EQUAL, LOW) between the two tanks connected by the valve.  
   - **HIGH**: Left tank level > Right tank level.  
   - **EQUAL**: Left tank level == Right tank level.  
   - **LOW**: Left tank level < Right tank level.  
2. **Apply Adjustment**: Reuse the shared tank comparison adjustment logic to apply the valve-specific rules for the comparison type.  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve and comparison | provides: adjustment rules]
   ```  
3. **Simultaneous Changes**: Apply all adjustments at once. If any tank's level drops below zero, set it to zero.  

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
