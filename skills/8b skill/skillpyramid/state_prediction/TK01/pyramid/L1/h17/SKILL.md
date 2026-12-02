---
name: state-prediction-tk01-h17
description: |
  Skill that delegates valve adjustment to the valve-comparison-adjustment skill based on the valve opened.
---

### Skill: Valve Action Rules Based on Comparison

**Purpose**  
Delegate valve adjustment to the valve-comparison-adjustment skill for consistent comparison-based adjustments.

**When to Use**  
When a valve (V1, V2, or V3) is opened, and adjustments are needed based on pairwise comparisons between connected tanks.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Identify the valve and its connected tanks** (e.g., V1 connects A and B).  
2. **Compare the left and right tank levels** (before the valve opens).  
3. [reuse skill: valve-comparison-adjustment | when: valve is opened | provides: comparison-based adjustment]  
4. **Apply the adjustments** returned by the valve-comparison-adjustment skill.  
5. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type and the valve's effect.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
