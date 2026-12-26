---
name: state-prediction-tk01-h01
description: |
  Skill: Valve Effects Based on Comparison with Reused Adjustment Logic
---

### Skill: Valve Effects Based on Comparison

**Purpose**  
Apply tank level adjustments based on pairwise comparisons between connected tanks using a standardized adjustment mechanism.

**When to Use**  
When a valve is opened, compare its connected tanks (left and right) before the action. Use the shared adjustment logic to determine changes.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Apply adjustments** using the shared comparison logic:  
   - **LOW (left < right):** [reuse skill: valve-comparison-adjustment | when: low comparison | provides: left decrease/right increase]  
   - **EQUAL (left == right):** [reuse skill: valve-comparison-adjustment | when: equal comparison | provides: right increase]  
   - **HIGH (left > right):** [reuse skill: valve-comparison-adjustment | when: high comparison | provides: left increase]  
3. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
