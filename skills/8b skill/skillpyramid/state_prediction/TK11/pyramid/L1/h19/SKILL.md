---
name: state-prediction-tk11-h19
description: |
  Skill: Valve Action Delta Inference from Trajectory H19 with Reuse
---

### Skill: Valve Action Delta Inference from Trajectory H19

**Supported Rules:**
1. **V2 (B and C):**
   - **LOW (B < C):** [reuse skill: valve-delta-rules | when: V2 LOW | provides: delta vector]
   - **HIGH (B > C):** Unresolved (no examples in trajectory)
   - **EQUAL (B = C):** Unresolved (no examples in trajectory)

2. **V3 (C and D):**
   - **HIGH (C > D):** [reuse skill: valve-delta-rules | when: V3 HIGH | provides: delta vector]
   - **EQUAL (C = D):** [reuse skill: valve-delta-rules | when: V3 EQUAL | provides: delta vector]
   - **LOW (C < D):** Unresolved (no examples in trajectory)

3. **V1 (A and B):**
   - **HIGH (A > B):** [reuse skill: valve-delta-rules | when: V1 HIGH | provides: delta vector]
   - **LOW (A < B):** Unresolved (no examples in trajectory)
   - **EQUAL (A = B):** Unresolved (no examples in trajectory)

**Observations:**
- The trajectory confirms rules for **V2 (LOW)**, **V3 (HIGH, EQUAL)**, and **V1 (HIGH)** via shared delta rules.
- **Untested cases** include V2 (HIGH/EQUAL), V3 (LOW), and all V1 cases except HIGH.
- The reward of 0 indicates the goal was not achieved, but the rules derived are consistent with the observed steps.

**Unresolved Cases:**
- **V2 (HIGH/EQUAL):** No data to infer deltas.
- **V3 (LOW):** No data to infer deltas.
- **V1 (LOW/EQUAL):** No data to infer deltas.

**Workflow:**
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.
2. Retrieve the corresponding delta vector from the shared `valve-delta-rules` skill for resolved cases.
3. Apply the delta to all four tanks (A, B, C, D) simultaneously using the shared rules.
4. Clamp any tank level below zero to zero.

**Verification:**
- Confirm the delta vector matches the valve and comparison case via the shared rules.
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.

**Constraints:**
- Only the specified valve is active; others remain unchanged.
- Deltas are fixed per valve/comparison case as defined in `valve-delta-rules`.
- Clamping to zero is enforced for negative values.
