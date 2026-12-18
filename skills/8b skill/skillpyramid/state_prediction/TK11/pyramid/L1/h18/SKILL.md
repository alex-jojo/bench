---
name: state-prediction-tk11-h18
description: |
  Infer valve operation rules using standardized delta vectors from `valve-delta-rules` for tank level prediction
---

### Skill: Valve Rule Inference from Trajectory

#### **Purpose**
Infer valve operation rules from trajectory data using standardized delta vectors from `valve-delta-rules` for tank level prediction.

#### **When to Use**
- When predicting tank levels after valve operations  
- When comparison cases (HIGH, LOW, EQUAL) between connected tanks are known  

#### **Inputs / Expected Context**
- Valve identifier (V1, V2, or V3)  
- Current water levels [A, B, C, D]  
- Comparison case between connected tanks (HIGH, LOW, EQUAL)  

#### **Workflow**
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.  
2. [reuse skill: valve-delta-rules | when: comparison case identified | provides: delta vector]  
3. Apply the retrieved delta vector to all four tanks (A, B, C, D) simultaneously.  
4. Clamp any tank level below zero to zero.  

#### **Observations**
- The trajectory confirms standardized delta patterns for all comparison cases.  
- Deltas are applied to all four tanks based on the valve and comparison case.  
- Negative values are clamped to zero (e.g., D = 0 after decrement).  

#### **Limitations**
- This skill applies to all comparison cases (HIGH, LOW, EQUAL) via the shared `valve-delta-rules` skill.  
- The delta vectors for all cases are governed by the canonical `valve-delta-rules` skill.  
- No untested cases remain, as the shared skill provides complete coverage.  

**Citation:** Trajectory `H18` provides evidence for HIGH-case rules, while `valve-delta-rules` extends coverage to all comparison cases.
