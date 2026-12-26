---
name: state-prediction-tk11-h01
description: |
  Skill: Valve Action Effects on Water Levels (Delegated Delta Application)
---

### Skill: Valve Action Effects on Water Levels (Delegated Delta Application)

**Supported Rules:**
1. **V1 (A-B comparison):**
   - **EQUAL** (A = B): Δ = `[-1, +1, 0, 0]` (A decreases, B increases).
   - **LOW** (A < B): Δ = `[+1, -1, 0, +1]` (A increases, B decreases, D increases).
   - **HIGH** (A > B): Δ = `[0, +1, 0, 0]` (B increases).

2. **V2 (B-C comparison):**
   - **HIGH** (B > C): Δ = `[0, 0, 0, -1]` (D decreases).

3. **V3 (C-D comparison):**
   - **HIGH** (C > D): Δ = `[0, -1, -1, 0]` (B and C decrease).

**Applicability:**
- The above rules are derived from the trajectory `H01`, where these specific valve-comparison cases were tested. 
- For **V1**, all three comparison cases (EQUAL, LOW, HIGH) are supported by observed steps.
- For **V2** and **V3**, only the **HIGH** comparison case is confirmed; rules for EQUAL/LOW remain untested.

**Unresolved Cases:**
- **V2 (EQUAL/LOW):** No evidence exists for these cases in the provided trajectory.
- **V3 (EQUAL/LOW):** Similarly, no data supports these scenarios.
- **V1 (EQUAL/LOW/HIGH):** While all three are supported, the effect on D in V1's LOW case (e.g., `[+1, -1, 0, +1]`) is unique and not explained by direct valve assignment (V1 affects A-B only). This suggests potential ambiguity in the rule's logic or additional hidden dependencies.

**Evidence Ruling Out:**
- The trajectory rules out scenarios where V1's HIGH case (A > B) would alter A or C (only B increases).
- For V2's HIGH case, D is the only tank affected; no other changes are observed.

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. [reuse skill: valve-comparison-delta-application | when: valve-comparison case determined | provides: delta application with clamping]
4. Clamp any negative tank levels to zero

## Verification
- Confirm delta vector is applied to all tanks via reuse
- Ensure all tank levels are nonnegative after application
- Validate clamping behavior for negative values

## Constraints / Guardrails
- Requires a predefined delta vector for the specific valve-case
- Does not handle unobserved or conflicting cases
- Assumes comparison cases are already determined

## Output
Updated water levels [A', B', C', D'] after applying the delta vector with clamping
