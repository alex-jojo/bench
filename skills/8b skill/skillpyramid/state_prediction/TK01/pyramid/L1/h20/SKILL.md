---
name: state-prediction-tk01-h20
description: |
  Infers valve effects on tank levels based on trajectory observations, delegating comparison adjustment logic to a shared skill.
---

### Skill: Valve Effect Inference from Trajectory H20

**Purpose**  
Infer valve effects on tank levels based on trajectory observations, delegating comparison adjustment logic to a shared skill.

**When to Use**  
When analyzing a trajectory with unverified valve behaviors, apply confirmed rules for V2 (LOW) and V3 (HIGH), and use symmetric assumptions for unverified cases.

**Inputs / Expected Context**  
- Current levels of tanks A, B, C, D.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Identify the valve** (V1, V2, or V3) and its connected tanks:  
   - V1: A and B  
   - V2: B and C  
   - V3: C and D  

2. **Compare the connected tanks** (left and right) before the valve opens:  
   - Use [reuse skill: valve-comparison-adjustment | when: comparison | provides: level adjustments] to determine the adjustment pattern.  

3. **Apply valve-specific rules** for V2 (LOW) and V3 (HIGH) if the comparison type matches.  
4. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type and valve-specific rules.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for all tanks after the valve's adjustment.
