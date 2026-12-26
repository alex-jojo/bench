---
name: state-prediction-tk10-h02
description: |
  Skill Output with reusable tank comparison adjustment logic
---

### Skill Output

**Skill: Valve Effects Based on Tank Comparisons**

**Purpose**  
Leverage standardized comparison and adjustment logic to predict tank level changes when a valve is opened. This skill delegates to the shared `tank-comparison-adjustment` skill for consistent, reusable behavior.

**When to Use**  
When a valve is opened, determine the comparison type (HIGH/EQUAL/LOW) between connected tanks and apply the corresponding adjustment using the shared skill.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. [reuse skill: tank-comparison-adjustment | when: valve is opened | provides: comparison-based level adjustments]  
   - Use the shared skill to determine comparison type (HIGH/EQUAL/LOW) between connected tanks.  
   - Apply the valve-specific adjustment rules defined in `tank-comparison-adjustment`.  
   - Ensure all changes are applied simultaneously with clamping to zero if necessary.  

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the shared skill's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.
