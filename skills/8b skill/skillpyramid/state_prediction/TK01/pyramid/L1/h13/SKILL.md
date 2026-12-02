---
name: state-prediction-tk01-h13
description: |
  Adjusts tank levels based on valve activation and pairwise comparisons using the valve-comparison-adjustment skill.
---

### Skill: Valve Adjustment Rules Based on Comparison (Revised)

**Purpose**  
Standardize tank level adjustments based on comparisons between connected tanks using the valve-comparison-adjustment skill.

**When to Use**  
When a valve is opened, compare its connected tanks (left and right) before the action. Apply adjustments using the valve-comparison-adjustment skill.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. [reuse skill: valve-comparison-adjustment | when: valve is opened | provides: adjusts tank levels based on comparison]  
3. **Apply the returned adjustments** to the connected tanks.  
4. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
