---
name: state-prediction-tk01-h10
description: |
  Skill: Valve Effect Rules Based on Comparison States with Reused Adjustment Logic
---

### Skill: Valve Effect Rules Based on Comparison States

#### **Purpose**  
Apply standardized tank level adjustments for specific valves based on pairwise comparisons, reusing a shared adjustment mechanism.

#### **When to Use**  
When a valve (V1, V2, or V3) is opened and its connected tanks require level adjustments according to comparison states.

#### **Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

#### **Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Trigger the shared adjustment logic** for the specified valve:  
   ```text
   [reuse skill: valve-comparison-adjustment | when: valve opens | provides: level adjustments]
   ```  
3. **Clamp values** to ensure no tank level drops below zero.  

#### **Verification**  
- Confirm adjustments match the comparison type and valve-specific rules.  
- Ensure tank levels are non-negative after changes.  

#### **Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

#### **Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
