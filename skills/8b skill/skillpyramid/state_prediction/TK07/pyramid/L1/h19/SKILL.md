---
name: state-prediction-tk07-h19
description: |
  Skill: Valve Delta Rules for Trajectory H19 with Reuse of Valve Delta Application
---

### Skill: Valve Delta Rules for Trajectory H19

**Supported Rules:**
- **Valve V1 (A & B):**
  - **Comparison HIGH (A > B):** Trigger delta application with `[0, -1, +1, 0]` vector.  
  - **Comparison LOW (A < B):** Trigger delta application with `[0, +1, -1, 0]` vector.  
  - **Comparison EQUAL (A == B):** Trigger delta application with `[0, 0, 0, 0]` vector.  

- **Valve V2 (B & C):**
  - **Comparison HIGH (B > C):** Trigger delta application with `[-1, +1, -1, 0]` vector.  
  - **Comparison LOW (B < C):** Trigger delta application with `[+1, -1, +1, 0]` vector.  
  - **Comparison EQUAL (B == C):** Trigger delta application with `[0, 0, 0, 0]` vector.  

- **Valve V3 (C & D):**
  - **Comparison HIGH (C > D):** Trigger delta application with `[+1, -1, +1, 0]` vector.  
  - **Comparison LOW (C < D):** Trigger delta application with `[-1, +1, -1, 0]` vector.  
  - **Comparison EQUAL (C == D):** Trigger delta application with `[0, 0, 0, 0]` vector.  

**Unresolved Cases:**  
- No explicit data for all comparison cases in the original trajectory.  

**Notes:**  
- Delta vectors are applied simultaneously to all four tanks via the shared skill.  
- Resulting levels below zero are clamped to zero.  
- This skill delegates delta application to the shared `valve-delta-application` skill.  

**Citations:**  
- Step 1 (H19): V2, LOW → delta `[-1, +1, -1, 0]`.  
- Step 2 (H19): V3, HIGH → delta `[+1, -1, +1, 0]`.  
- Step 4 (H19): V1, HIGH → delta `[0, -1, +1, 0]`.

[reuse skill: valve-delta-application | when: valve-action-detected | provides: delta-vector-application]
