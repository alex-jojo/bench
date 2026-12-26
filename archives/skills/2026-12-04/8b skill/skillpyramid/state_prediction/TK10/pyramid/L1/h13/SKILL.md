---
name: state-prediction-tk10-h13
description: |
  Apply valve effect rules by reusing standardized tank comparison and adjustment logic
---

### Skill: Valve Effect Rules via Shared Comparison

**Purpose**  
Delegate valve adjustment logic to a standardized comparison component, ensuring consistent behavior across all valve types.

**When to Use**  
When a valve (V1, V2, or V3) is opened, trigger this skill to apply its specific adjustment rules through the shared comparison mechanism.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Trigger Shared Logic**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: standardized adjustment]
   ```  
   Use the shared skill to:  
   - Compare connected tanks (V1: A-B, V2: B-C, V3: C-D).  
   - Apply valve-specific rules for HIGH, EQUAL, or LOW comparisons.  
   - Execute simultaneous level changes with clamping.  

**Verification**  
- Confirm the shared skill's adjustments match the valve's observed behavior (e.g., V1 increases A when A > B).  
- Validate that untested cases (EQUAL, reversed comparisons) are handled consistently with the shared logic.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.
