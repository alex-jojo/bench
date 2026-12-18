---
name: state-prediction-tk08-h11
description: |
  Skill: Valve Delta Rules and Applicability with Reuse
---

### Skill: Valve Delta Rules and Applicability

**Workflow**
1. Identify the valve and comparison case from the input.
2. [reuse skill: valve-delta-vectors-for-comparison-cases | when: valve action and comparison case are known | provides: delta vector application to all four tanks]
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Clamp all values to ≥0.

**Verification**
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 LOW in H01, V2 HIGH in H04).

**Constraints / Guardrails**
- Only applies to specified comparison cases; untested cases (e.g., V2 EQUAL) are not supported.
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.
- Clamps negative values to zero.

**Output**
- Updated water levels [A, B, C, D] after applying the valve's delta vector.
