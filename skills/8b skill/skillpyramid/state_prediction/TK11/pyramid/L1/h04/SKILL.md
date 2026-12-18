---
name: state-prediction-tk11-h04
description: |
  Skill: Valve Delta Rules and Applicability with Reuse
---

[reuse skill: valve-delta-rules | when: valve-comparison-case | provides: delta-vector]

**Key Observations:**
- Delta vectors apply to **all four tanks** simultaneously, even if the valve connects only two.
- The trajectory confirms that **comparison cases** (HIGH, EQUAL, LOW) for the connected tanks determine the delta vector.
- Negative levels are clamped to zero after applying the delta.

**Example Evidence:**
- **Trajectory H04, Step 1 (V3, EQUAL):** `[0, -1, +1, -1]` (B↓1, C↑1, D↓1).
- **Trajectory H04, Step 8 (V3, LOW):** `[0, +1, 0, 0]` (B↑1, others unchanged).

**Workflow:**
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.
2. Retrieve the corresponding delta vector from the referenced rules.
3. Apply the delta to all four tanks (A, B, C, D) simultaneously.
4. Clamp any tank level below zero to zero.

**Verification:**
- Confirm the delta vector matches the valve and comparison case.
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.

**Constraints / Guardrails:**
- Only the specified valve is active; others remain unchanged.
- Deltas are fixed per valve/comparison case and cannot be modified.
- Clamping to zero is enforced for negative values.
