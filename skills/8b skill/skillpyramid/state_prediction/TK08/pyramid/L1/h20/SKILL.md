---
name: state-prediction-tk08-h20
description: |
  Predicts water levels in four tanks after a specified valve opens using shared delta rules
---

## Skill: Valve Delta Prediction with Shared Rules

### Purpose
Predicts water levels in four tanks after a specified valve opens, using a shared delta vector lookup.

### When to Use
- When a valve (V1/V2/V3) is opened with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

### Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1/V2/V3)
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks

### Workflow
1. Identify the valve and comparison case from the input.
2. [reuse skill: valve-delta-vectors-for-comparison-cases | when: valve and comparison case identified | provides: delta vector for all four tanks]
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Clamp all values to ≥0.

### Verification
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 LOW in H01, V2 HIGH in H04).

### Constraints / Guardrails
- Only applies to specified comparison cases; untested cases (e.g., V2 EQUAL) are not supported.
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.
- Clamps negative values to zero.

### Output
- Updated water levels [A, B, C, D] after applying the valve's delta vector.
