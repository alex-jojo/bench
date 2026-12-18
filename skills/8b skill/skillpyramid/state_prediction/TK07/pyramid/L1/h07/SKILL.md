---
name: state-prediction-tk07-h07
description: |
  Skill: Valve Delta Rules for Tanks A, B, C, D with delta application delegation
---

### Skill: Valve Delta Rules for Tanks A, B, C, D

**Purpose**  
Determine valve-comparison cases (HIGH/EQUAL/LOW) for specified valves (V1, V2, V3) and trigger the `valve-delta-application` skill to apply corresponding delta vectors to all four tanks.

**When to Use**  
- When a valve (V1, V2, or V3) is specified to open.  
- When the task requires determining the comparison case between connected tanks (A-B for V1, B-C for V2, C-D for V3) and delegating delta application to a shared skill.  

**Inputs / Expected Context**  
- Current water levels of tanks A, B, C, D in [A, B, C, D] order.  
- Specified valve (V1, V2, or V3) to open.  

**Workflow**  
1. **Determine Valve Connection**:  
   - For the specified valve, identify its connected tanks:  
     - V1: A and B  
     - V2: B and C  
     - V3: C and D  

2. **Classify Comparison Case**:  
   - Compare the levels of the connected tanks:  
     - HIGH: Left tank level > Right tank level  
     - EQUAL: Left tank level == Right tank level  
     - LOW: Left tank level < Right tank level  

3. **Trigger Delta Application**:  
   - Use the `valve-delta-application` skill with the determined valve and comparison case to apply the corresponding delta vector to all four tanks.  

**Verification**  
- Confirm that the comparison case is correctly identified based on the valve's connected tanks.  
- Ensure the `valve-delta-application` skill is invoked with the correct parameters.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Delta vectors are predefined in `valve-delta-application` and applied simultaneously to all tanks.  
- Negative values are clamped to zero after delta application.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.  

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-application]
