---
name: state-prediction-tk10-h07
description: |
  Skill: Observed Valve Effects for Comparison Cases with Delta Vector Reuse
---

### Skill: Observed Valve Effects for Comparison Cases

**Rules Extracted from Trajectory H07:**
- **Valve V1 (A and B):**  
  - When **A < B** (LOW), the change vector is `[0, -1, 0, +1]`.  
    *Example:* Opening V1 on `[4,7,8,10]` (A=4 < B=7) reduces B by 1 and increases D by 1, resulting in `[4,6,8,11]`.

- **Valve V2 (B and C):**  
  - When **B < C** (LOW), the change vector is `[0, 0, 0, +1]`.  
    *Example:* Opening V2 on `[4,6,8,11]` (B=6 < C=8) increases D by 1, resulting in `[4,6,8,12]`.

**Unresolved Cases:**
- **Other comparison cases (HIGH, EQUAL)** for V1 and V2 are **not tested** in this trajectory.  
- **Valve V3 (C and D)** is **not used** in the recorded steps, so its rules remain **unconfirmed**.

**Evidence:**
- The trajectory successfully reaches the goal `[4,5,8,15]` using the observed rules, confirming their validity for the tested cases.  
- No contradictions or untested possibilities are identified in the provided data.  

**Note:** This skill applies only to the specific comparison cases and valves observed in the given trajectory. Other scenarios may require additional data.

[reuse skill: delta-vector-application | when: valve and comparison case determined | provides: delta vector application]

## Purpose
Applies specific valve-comparison rules by reusing the delta vector application mechanism for tank level updates.

## When to Use
- When applying observed valve effects based on comparison cases (LOW, HIGH, EQUAL)
- After determining the valve and comparison case from tank levels

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair

## Workflow
1. Determine the valve and comparison case (e.g., V1 LOW when A < B).
2. Retrieve the delta vector for the specified valve-comparison pair.
3. [reuse skill: delta-vector-application] to apply the delta vector to all four tanks simultaneously:
   - next_state[i] = max(0, before[i] + delta[i])
4. Return the new state [A', B', C', D'] with updated levels.

## Verification
- Confirm the delta-vector-application skill is used for parallel tank updates.
- Verify levels are clamped to zero if negative.
- Ensure the new state matches expected outcomes for tested cases.

## Constraints / Guardrails
- Only applies to explicitly defined valve-comparison delta vectors.
- Delegates delta application to the shared delta-vector-application skill.
- No partial updates; all deltas are applied at once.

## Output
- New state [A', B', C', D'] with updated levels after delta application
