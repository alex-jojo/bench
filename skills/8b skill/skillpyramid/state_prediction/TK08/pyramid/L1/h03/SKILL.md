---
name: state-prediction-tk08-h03
description: |
  Skill: Valve Delta Rules from Trajectory H03 (reused from canonical valve-delta-vectors)
---

### Skill: Valve Delta Rules from Trajectory H03 (reused from canonical valve-delta-vectors)

**Supported Rules**
- **V1 (A & B):**
  - **LOW (A < B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW]
  - **EQUAL (A = B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL]
  - **HIGH (A > B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH]

- **V2 (B & C):**
  - **HIGH (B > C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH]
  - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL]

- **V3 (C & D):**
  - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW]
  - **EQUAL (C = D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL]

**Unresolved Cases:**
- **V3 (HIGH C > D):** No evidence in trajectory H03.
- **V1 (HIGH A > B, EQUAL A = B):** No evidence in trajectory H03.
- **V2 (LOW B < C):** No evidence in trajectory H03.

**Observations:**
- The rules are derived from trajectory H03, with delta vectors now delegated to the canonical valve-delta-vectors skill.
- Unresolved cases remain unchanged, as they lack evidence in H03.

**Applicability:**
- These rules apply only to observed cases in H03. For other scenarios, additional data would be required to validate or refute alternative delta vectors.

**When to Use**
- When a valve (V1/V2/V3) is opened with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

**Inputs / Expected Context**
- Current water levels [A, B, C, D]
- Specified valve action (V1/V2/V3)
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks

**Workflow**
1. Identify the valve and comparison case from the input.
2. Retrieve the corresponding delta vector from the canonical valve-delta-vectors skill via reuse reference.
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
