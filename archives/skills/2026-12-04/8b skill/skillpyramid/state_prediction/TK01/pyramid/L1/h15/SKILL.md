---
name: state-prediction-tk01-h15
description: |
  Skill: Valve Effect Rules Based on Comparison with Reuse
---

### Skill: Valve Effect Rules Based on Comparison with Reuse

**Purpose**  
Apply standardized tank level adjustments based on pairwise comparisons using a reusable valve-comparison-adjustment skill.

**When to Use**  
When a valve is opened, determine its connected tanks (V1: A-B, V2: B-C, V3: C-D) and invoke the reusable valve-comparison-adjustment skill.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Identify the valve and its connected tanks** (V1: A-B, V2: B-C, V3: C-D).  
2. **Compare the left and right tank levels** (before the valve opens).  
3. [reuse skill: valve-comparison-adjustment | when: valve opens | provides: standardized comparison-based adjustments]  
4. **Apply the adjustment** from the skill:  
   - **LOW (left < right):** Decrease left tank by 1, increase right tank by 1.  
   - **EQUAL (left == right):** Increase right tank by 1.  
   - **HIGH (left > right):** Increase left tank by 1.  
5. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
