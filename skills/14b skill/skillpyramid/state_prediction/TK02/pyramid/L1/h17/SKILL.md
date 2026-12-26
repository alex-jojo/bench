---
name: state-prediction-tk02-h17
description: |
  Skill: Valve Action Effects from Trajectory H17 with Delta Application Reuse
---

### Skill: Valve Action Effects from Trajectory H17 with Delta Application Reuse

**Observed Rules:**
- **V3 (C-D)**:
  - **EQUAL (C=D)**: Apply `[-1, -1, +1, 0]` (e.g., step 1: [8,3,6,6] → [7,2,7,6]).
  - **LOW (C < D)**: Apply `[-1, 0, -1, 0]` (e.g., steps 4-5: [5,4,7,8] → [4,4,6,8] and [4,4,6,8] → [3,4,5,8]).

- **V2 (B-C)**:
  - **LOW (B < C)**: Apply `[-1, +1, 0, +1]` (e.g., steps 2-3: [7,2,7,6] → [6,3,7,7] and [6,3,7,7] → [5,4,7,8]).

**Unresolved Cases:**
- **V2 (B-C)**: No evidence for **HIGH (B > C)** or **EQUAL (B=C)**.
- **V3 (C-D)**: No evidence for **HIGH (C > D)**.

**Applicability:**
- The observed rules align with the trajectory’s valve actions and transitions. For example, V3’s EQUAL case matches the first step, and V2’s LOW case matches steps 2-3.
- Unconfirmed cases (e.g., V2 HIGH/EQUAL, V3 HIGH) remain speculative due to insufficient data.

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: valve action | provides: delta vector application]
5. Clamp any resulting negative values to zero (handled by shared skill)

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was applied correctly to all four tanks using the shared skill
- Ensure negative levels are clamped to zero (via shared skill logic)

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must be predefined for all comparison cases (as per trajectory H17 rules)
- Negative tank levels are not allowed (clamped to zero via shared skill)

## Output
Updated water levels [A', B', C', D'] after applying the delta vector through the shared valve-delta-application skill
