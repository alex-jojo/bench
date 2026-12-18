---
name: state-prediction-tk05-h20
description: |
  Skill: Valve Rule Inference from Trajectory Observations with Reuse
---

### Skill: Valve Rule Inference from Trajectory Observations

#### **Supported Rules**
1. **Valve V3 (C and D):**
   - **EQUAL (C = D):** Δ = [0, 0, 0, +1]  
     *Example:* Step 1 (C=8, D=8 → D increases by 1).
   - **LOW (C < D):** Δ = [0, -1, +1, +1]  
     *Example:* Step 2 (C=8, D=9 → B decreases by 1, C and D increase by 1).
   - **HIGH (C > D):** Δ = [0, -1, 0, -1]  
     *Example:* Step 6 (C=12, D=10 → B and D decrease by 1).

2. **Valve V2 (B and C):**
   - **LOW (B < C):** Δ = [1, 0, 1, 0]  
     *Example:* Steps 3–5 (B=6, C=9 → A and C increase by 1).

3. **Valve V1 (A and B):**
   - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
     *Example:* Step 7 (A=5, B=5 → A decreases by 1).

#### **Unresolved Cases**
- **V1 (HIGH or LOW):** No examples in the trajectory. Rules for these cases are **untested** and **unknown**.
- **V2 (HIGH or EQUAL):** No examples in the trajectory. Rules for these cases are **untested** and **unknown**.

#### **Key Observations**
- The trajectory confirms that **V3's rules are fully established** for all three comparison cases.
- **V2's rules are only confirmed for LOW** (B < C), while **V1's rules are confirmed only for EQUAL** (A = B).
- **Budget exhaustion** (reward=0) in the trajectory suggests the sequence of actions did not reach the goal, but this does not invalidate the inferred rules for the observed cases.

## Workflow
1. [reuse skill: valve-delta-rule-comparison-cases | when: determining delta vector | provides: standardized delta logic]  
   Use the shared skill to compute delta vectors based on tank comparisons and valve actions.
2. Apply the computed delta vector to all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Verification
- Confirm deltas match observed examples (e.g., V1 LOW reduces A by 1 and increases C by 1).
- Ensure levels are clamped to ≥0 after updates.

## Constraints / Guardrails
- **Unresolved Cases**: Rules for V1 EQUAL/HIGH, V2 EQUAL/HIGH, and V3 EQUAL/HIGH are untested and may vary.
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.
- **Clamping**: Negative results are set to 0.
