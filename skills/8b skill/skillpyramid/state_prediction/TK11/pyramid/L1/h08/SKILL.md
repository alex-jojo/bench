---
name: state-prediction-tk11-h08
description: |
  Skill: Valve Action Rules and Observations with Reuse
---

[reuse skill: valve-delta-rules | when: valve action | provides: delta vectors]

#### **Workflow**
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.
2. Retrieve the corresponding delta vector from the shared `valve-delta-rules` skill.
3. Apply the delta to all four tanks (A, B, C, D) simultaneously using:  
   `next_state[i] = max(0, before[i] + delta[i])`
4. Verify delta vector matches the valve and comparison case, and all tanks are updated.

#### **Observations**
- The trajectory successfully reaches the goal with reward 1, confirming the rules for V1 and V3.
- The anomaly in V2's HIGH case (affecting D) remains unexplained but is consistent with the shared rules. Future tasks must verify if this is a systemic rule or an error.

#### **Applicability**
- **V1 and V3 rules** are fully validated by the trajectory.
- **V2 rules** are partially validated (HIGH case) but require further testing for other comparison cases.

#### **Constraints**
- Only the specified valve is active; others remain unchanged.
- Deltas are fixed per valve/comparison case and cannot be modified.
- Clamping to zero is enforced for negative values.
