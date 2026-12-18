---
name: state-prediction-tk11-h01
description: |
  Predicts tank levels after opening a specified valve using shared delta rules
---

### Skill: Valve Delta Prediction (Reused)

**Purpose**
Applies fixed delta vectors to tank levels based on valve and comparison case using shared rules.

**When to Use**
- When predicting tank levels after opening a single valve (V1/V2/V3)
- When comparison cases (HIGH/LOW/EQUAL) between connected tanks are known

**Inputs / Expected Context**
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, V3)
- Comparison case between connected tanks (HIGH/LOW/EQUAL)

**Workflow**
1. [reuse skill: valve-delta-rules | when: valve and comparison case known | provides: delta vector]
2. Apply delta vector to all four tanks simultaneously
3. Clamp any tank level below zero to zero

**Verification**
- Confirm delta vector matches valve and comparison case
- Ensure all four tanks are updated with the delta
- Verify negative levels are clamped to zero

**Constraints / Guardrails**
- Only the specified valve is active; others remain unchanged
- Deltas are fixed per valve/comparison case
- Clamping to zero is enforced for negative values

**Output**
New water levels [A', B', C', D'] after valve operation
