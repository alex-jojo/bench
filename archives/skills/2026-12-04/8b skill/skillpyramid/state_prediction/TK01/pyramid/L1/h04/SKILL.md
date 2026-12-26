---
name: state-prediction-tk01-h04
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Effects Based on Tank Comparisons with Reused Adjustment Logic

**Purpose**  
Standardize tank level adjustments for valves by reusing a shared comparison-based adjustment mechanism.

**When to Use**  
When a valve (V1, V2, or V3) is opened, compare its connected tanks (left and right) before the action and apply adjustments using the shared logic.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Identify the valve** (V1, V2, or V3) and its connected tanks (left and right).  
2. **Compare the left and right tank levels** (before the valve opens).  
3. **Apply adjustments** using the shared logic:  
   ```text
   [reuse skill: valve-comparison-adjustment | when: comparison | provides: level adjustments]
   ```  
4. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type (LOW, EQUAL, HIGH).  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
