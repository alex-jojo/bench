---
name: state-prediction-tk11-h03
description: |
  Skill: Valve Delta Rules Based on Comparison Cases (reuses valve-delta-rules)
---

### Skill: Valve Delta Rules Based on Comparison Cases (reuses valve-delta-rules)

**Purpose**  
Applies fixed delta vectors to four tanks based on valve comparison cases, reusing canonical rules from `valve-delta-rules`.

**When to Use**  
When predicting tank levels after opening a valve (V1, V2, or V3) based on comparison between connected tanks.

**Inputs / Expected Context**  
- Current water levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, LOW, EQUAL) between connected tanks  

**Workflow**  
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.  
2. [reuse skill: valve-delta-rules | when: valve and comparison case | provides: delta vector]  
3. Apply the delta vector to all four tanks (A, B, C, D) simultaneously.  
4. Clamp any tank level below zero to zero.  

**Verification**  
- Confirm the delta vector matches the valve and comparison case.  
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Deltas are fixed per valve/comparison case (see `valve-delta-rules`).  
- Clamping to zero is enforced for negative values.  

**Output**  
Updated water levels [A, B, C, D] after applying the valve's delta vector.
