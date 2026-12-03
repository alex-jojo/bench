---
name: state-prediction-tk10-h10
description: |
  Skill: Valve Effect Rule Based on Tank Comparison with Reused Adjustment Logic
---

### Skill: Valve Effect Rule Based on Tank Comparison

**Purpose**  
Apply valve adjustments based on tank comparisons using standardized logic from the tank-comparison-adjustment skill.

**When to Use**  
When a valve is opened, determine the comparison between connected tanks and apply valve-specific adjustments. This rule is validated by trajectory H10.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Input Parameters**: Receive current tank levels [A, B, C, D] and the valve being opened.  
2. **Reuse Adjustment Logic**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: comparison and adjustment]
   ```  
   - Pass the current levels and valve type to the shared skill.  
3. **Output Result**: Return the updated tank levels after applying the adjustment.  

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the valve's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.
