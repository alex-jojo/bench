---
name: state-prediction-tk11-h16
description: |
  Predicts tank levels after valve operation using shared delta rules from valve-delta-rules
---

### Skill: Valve Delta Prediction (Reused from Valve Delta Rules)

**Purpose**  
Applies standardized delta rules from the shared valve-delta-rules skill to predict tank levels after valve activation.

**When to Use**  
When predicting water levels after opening a specified valve (V1, V2, or V3) based on comparison cases (HIGH, LOW, EQUAL) between connected tanks.

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, LOW, EQUAL) between connected tanks  

**Workflow**  
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.  
2. [reuse skill: valve-delta-rules | when: valve and comparison case | provides: delta vector]  
3. Apply the retrieved delta vector to all four tanks simultaneously.  
4. Clamp any tank level below zero to zero.  

**Verification**  
- Confirm the delta vector matches the valve and comparison case from the shared rules.  
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Deltas are fixed per valve/comparison case as defined in the shared skill.  
- Clamping to zero is enforced for negative values.  

**Output**  
Updated tank levels [A, B, C, D] after applying the valve's delta vector.
