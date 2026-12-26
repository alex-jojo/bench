---
name: state-prediction-tk01-h03
description: |
  Predicts tank level changes when valves are opened using standardized comparison adjustments
---

### Skill: Valve Effects with Standardized Adjustments

**Purpose**  
Predicts tank level changes when valves V1, V2, or V3 are opened by delegating comparison-based adjustments to a shared skill.

**When to Use**  
When predicting outcomes of opening valves V1 (A-B), V2 (B-C), or V3 (C-D) based on current tank levels.

**Inputs / Expected Context**  
- Current levels of tanks A, B, C, D.  
- Specification of which valve (V1, V2, or V3) is opened.  

**Workflow**  
1. **Identify connected tanks** based on the opened valve:  
   - V1: Tanks A and B  
   - V2: Tanks B and C  
   - V3: Tanks C and D  
2. **Trigger the shared adjustment logic** for the connected tanks:  
   [reuse skill: valve-comparison-adjustment | when: valve is opened | provides: level adjustments for connected tanks]  
3. **Apply adjustments** as defined in the shared skill.  

**Verification**  
- Confirm adjustments match the comparison type (LOW, EQUAL, HIGH) for the connected tanks.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments apply simultaneously to connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for all four tanks after the valve's adjustment.
