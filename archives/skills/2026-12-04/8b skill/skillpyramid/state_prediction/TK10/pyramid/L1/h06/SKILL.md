---
name: state-prediction-tk10-h06
description: |
  Trigger tank comparison adjustment for valve effects using shared logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Purpose**  
Delegate tank comparison and adjustment to the shared skill when a valve is opened, ensuring consistent behavior without reimplementing comparison rules.

**When to Use**  
When a valve (V1, V2, or V3) is opened, trigger the shared tank comparison adjustment logic to handle standardized behavior.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Delegate Comparison and Adjustment**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: comparison and adjustment]
   ```  
   Use the shared skill to determine the comparison type (HIGH/EQUAL/LOW) between connected tanks and apply the corresponding valve-specific adjustments.  
2. **Verify Execution**: Confirm the shared skill handles all adjustments, including simultaneous changes and clamping to zero.  

**Verification**  
- Ensure the shared skill correctly processes the valve's adjustment rules.  
- Validate that no local logic overrides the shared behavior.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- No local implementation of comparison logic or adjustment rules.  
- Adjustments are limited to -1, 0, or +1 per tank, with clamping to zero.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment via the shared skill.
