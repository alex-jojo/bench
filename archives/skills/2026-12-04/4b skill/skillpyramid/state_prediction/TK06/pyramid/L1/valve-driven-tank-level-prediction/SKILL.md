---
name: valve-driven-tank-level-prediction
description: |
  **Skill Output:**
---

**Skill Output:**

This skill abstracts the core mechanism of predicting tank level changes based on valve comparisons. It encapsulates the shared procedural schema of applying valve effects according to tank comparisons (HIGH, EQUAL, LOW) while preserving the constraints of simultaneous tank updates and clamping to zero.

**Purpose**  
To provide a high-level framework for predicting tank level adjustments based on valve comparisons, abstracting the common logic across multiple lower-level skills.

**When to Use**  
When predicting tank level changes for a system with three valves (V1, V2, V3) that affect pairs of tanks (A-B, B-C, C-D), where each valve's effect depends on the comparison between its assigned tanks.

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Active valve (V1, V2, or V3)  
- Comparison result between assigned tanks (HIGH, EQUAL, LOW)  

**Workflow**  
1. **Compare Assigned Tanks**: Determine the relationship between the left and right tanks of the active valve (e.g., B vs. C for V2).  
2. **Apply Valve Effect**:  
   - **HIGH**: Increase the right tank by 1, decrease the left tank by 1 (or other consistent changes based on observed patterns).  
   - **EQUAL**: No change to either tank.  
   - **LOW**: Decrease the right tank by 1, increase the left tank by 1 (or other consistent changes based on observed patterns).  
3. **Update Tank Levels**: Apply changes simultaneously to all affected tanks, clamping values to zero if negative.  

**Verification**  
- Confirm that tank levels align with observed patterns in lower-level skills (e.g., V1 affects A/B, V2 affects B/C, V3 affects C/D).  
- Validate that untested cases (EQUAL/LOW for valves) are handled consistently across skills.  

**Constraints / Guardrails**  
- Changes are limited to -1, 0, or +1 for all tanks.  
- Negative tank levels are clamped to zero.  
- Valve effects are strictly determined by the comparison of assigned tanks, not other tanks.  

**Output**  
Predicted tank levels [A, B, C, D] after applying the valve's effect based on the comparison between its assigned tanks.
