---
name: state-prediction-tk08-h18
description: |
  Skill: Valve Behavior Rules Based on Tank Comparisons (reused from canonical delta vectors)
---

### Skill: Valve Behavior Rules Based on Tank Comparisons (reused from canonical delta vectors)

#### **Supported Rules**
[reuse skill: valve-delta-vectors-for-comparison-cases | when: valve and comparison case identified | provides: delta vector application]

#### **Workflow**
1. Identify the specified valve (V1/V2/V3) and comparison case (LOW/EQUAL/HIGH) between its connected tanks.
2. Retrieve the corresponding delta vector from the canonical valve-delta-vectors-for-comparison-cases skill.
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Clamp all values to ≥0.

#### **Inputs / Expected Context**
- Current water levels [A, B, C, D]
- Specified valve action (V1/V2/V3)
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks

#### **Verification**
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 LOW in H01, V2 HIGH in H04).

#### **Constraints / Guardrails**
- Only applies to comparison cases covered by the canonical delta vectors skill.
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.
- Clamps negative values to zero.

#### **Applicability**
These rules delegate to the canonical valve-delta-vectors-for-comparison-cases skill, which provides standardized delta vector application for all supported valve-comparison pairs. Uncovered cases (e.g., V2 EQUAL) remain untested and require explicit handling.
