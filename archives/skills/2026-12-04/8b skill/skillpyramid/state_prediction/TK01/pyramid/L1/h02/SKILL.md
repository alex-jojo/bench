---
name: state-prediction-tk01-h02
description: |
  Skill: Valve Action Rules Based on Comparison with Reuse of Standard Adjustment Logic
---

### Skill: Valve Action Rules Based on Comparison

**Purpose**  
Apply standardized tank level adjustments for valve actions based on pairwise comparisons, delegating core logic to a reusable skill.

**When to Use**  
When a valve (V1, V2, or V3) is opened, compare its connected tanks (left and right) before the action. Use the shared adjustment logic to determine level changes.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Delegate adjustment logic** to the shared skill:  
   ```text
   [reuse skill: valve-comparison-adjustment | when: valve opens | provides: standardized level adjustments]
   ```  
3. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type (LOW/EQUAL/HIGH).  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
