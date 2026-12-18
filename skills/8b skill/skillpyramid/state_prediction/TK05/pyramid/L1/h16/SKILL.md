---
name: state-prediction-tk05-h16
description: |
  Skill: Valve Rule Inference from Trajectory H16 with Shared Delta Logic
---

### Skill: Valve Rule Inference from Trajectory H16

#### **Supported Rules**
1. **Valve V1 (A and B):**
   - **Comparison Case: HIGH (A > B)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V1 HIGH | provides: [-1, +1, 0, +1]]  
   - **Comparison Case: EQUAL (A = B)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V1 EQUAL | provides: [-1, 0, 0, 0]]  
   - **Comparison Case: LOW (A < B)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V1 LOW | provides: [-1, 0, +1, 0]]  

2. **Valve V2 (B and C):**
   - **Comparison Case: HIGH (B > C)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V2 HIGH | provides: [0, 0, +1, 0]]  
   - **Comparison Case: EQUAL (B = C)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V2 EQUAL | provides: [-1, 0, +1, -1]]  
   - **Comparison Case: LOW (B < C)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V2 LOW | provides: [+1, 0, +1, 0]]  

3. **Valve V3 (C and D):**
   - **Comparison Case: HIGH (C > D)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V3 HIGH | provides: [0, -1, 0, -1]]  
   - **Comparison Case: EQUAL (C = D)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V3 EQUAL | provides: [0, 0, 0, +1]]  
   - **Comparison Case: LOW (C < D)**  
     [reuse skill: valve-delta-rule-comparison-cases | when: V3 LOW | provides: [0, -1, +1, +1]]  

#### **Workflow**
1. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (e.g., A vs B for V1).
2. **Select Delta Vector**: Use the predefined delta for the valve and comparison case via the shared skill.
3. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.

#### **Verification**
- Confirm deltas match observed examples (e.g., V1 LOW reduces A by 1 and increases C by 1).
- Ensure levels are clamped to ≥0 after updates.

#### **Constraints / Guardrails**
- **Unresolved Cases**: Rules for V1 EQUAL/HIGH, V2 EQUAL/HIGH, and V3 EQUAL/HIGH are untested and may vary.
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.
- **Clamping**: Negative results are set to 0.
