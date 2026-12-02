---
name: state-prediction-tk01-h18
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Effect Rules Based on Tank Comparisons with Reused Adjustment Logic

**Purpose**  
Standardize tank level adjustments based on comparisons between connected tanks using a shared atomic operation from `valve-comparison-adjustment`.

**When to Use**  
When a valve is opened, compare its connected tanks (left and right) before the action. Apply adjustments based on the comparison type (LOW, EQUAL, HIGH) using the shared atomic operation.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Apply adjustments** using the shared atomic operation:  
   ```text
   [reuse skill: valve-comparison-adjustment | when: comparison triggered | provides: level adjustments]
   ```  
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
