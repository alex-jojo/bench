---
name: state-prediction-tk11-h02
description: |
  Skill: Valve Rule Inference from Trajectory with Reuse of Shared Delta Rules
---

### Skill: Valve Rule Inference from Trajectory

[reuse skill: valve-delta-rules | when: valve comparison cases | provides: delta vectors for V1, V2, V3]

#### **Key Observations**  
- **Delta vectors apply to all four tanks** simultaneously, even if the valve only connects two tanks.  
- **Negative levels are clamped to zero** (e.g., if a tank’s level drops below zero after applying Δ).  
- **Valve V2’s HIGH case** (B > C) is untested in the given data.  

#### **Unresolved Cases**  
- **Valve V1 (A and B):** No steps in the trajectory involve V1.  
- **Valve V2’s HIGH case:** No evidence to confirm or refute its rule.  

#### **Applicability**  
These rules are derived from the observed trajectory (ID: H02) and apply to the specified valves and comparison cases. They cannot be generalized to other scenarios without further data.
