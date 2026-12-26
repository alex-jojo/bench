---
name: state-prediction-tk05-h01
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Comparison Logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Purpose**  
Apply valve-specific adjustments to tank levels using the shared comparison adjustment logic.

**When to Use**  
- When a valve opens and requires comparison-based level adjustments.  
- When the comparison result (HIGH, EQUAL, LOW) determines the adjustment direction.  

**Inputs / Expected Context**  
- Current levels of the two tanks connected by the valve (e.g., A and B for V1).  
- The valve type (V1, V2, or V3) being activated.  

**Workflow**  
1. **Compare Tanks**: Determine if the left tank's level is HIGH (>), EQUAL (=), or LOW (<) compared to the right tank.  
2. **Apply Adjustment**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opens | provides: level changes based on comparison]
   ```  
   Pass the valve type (V1, V2, V3) and comparison result (HIGH, EQUAL, LOW) to the shared skill.  
3. **Simultaneous Changes**: Adjust all affected tanks' levels at once.  
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.  

**Verification**  
- Confirm that adjustments are applied only to the specified valve's connected tanks.  
- Ensure all changes occur simultaneously and are based on the comparison result.  
- Validate that tanks are clamped to zero if levels go negative.  

**Constraints / Guardrails**  
- Only the specified valve's adjustment rules are applied.  
- Other valves remain inactive.  
- No external factors affect the adjustment logic.  

**Output**  
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
