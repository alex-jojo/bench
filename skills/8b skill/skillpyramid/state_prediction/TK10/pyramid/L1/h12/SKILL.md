---
name: state-prediction-tk10-h12
description: |
  Skill: Valve Rule Inference from Trajectory H12 with delta-vector-application reuse
---

### Skill: Valve Rule Inference from Trajectory H12

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Δ = [0, -1, 0, +1]  
     *Example:* Step 4 (before [5,6,6,5], after [5,5,6,6]).  
   - **EQUAL (A = B):** Δ = [0, +1, 0, 0]  
     *Example:* Step 5 (before [5,5,6,6], after [5,6,6,6]).  
   - **HIGH (A > B):** *Unresolved* (no observed cases).

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):** Δ = [0, -1, 0, +1]  
     *Example:* Step 1 (before [4,6,6,4], after [4,5,6,5]).  
   - **LOW (B < C):** Δ = [0, 0, 0, +1]  
     *Example:* Step 2 (before [4,5,6,5], after [4,5,6,6]).  
   - **HIGH (B > C):** *Unresolved* (no observed cases).

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Δ = [0, 0, 0, 0]  
     *Example:* Step 3 (before [5,6,6,5], after [5,6,6,5]).  
   - **LOW (C < D) and EQUAL (C = D):** *Unresolved* (no observed cases).

**Observations:**
- **D's behavior:** In multiple steps, opening V1 or V2 increases D by 1, suggesting an unexplained dependency. This may indicate an error in the problem setup or an unmodeled interaction between valves.
- **Untested cases:** All comparison cases for V3's LOW/EQUAL and V1's HIGH are untested. The rules for V2's HIGH remain unresolved.
- **Goal failure:** The trajectory's reward of 0 indicates the goal [4,4,6,8] was not achieved within the budget, despite correct application of observed rules.

**Unresolved Possibilities:**
- The delta for D may depend on other factors (e.g., valve interactions or unmodeled rules).
- The absence of data for V3's LOW/EQUAL and V1's HIGH cases prevents generalization. 

**Applicability:** These rules apply only to the observed cases in trajectory H12. Future instances may require additional data to validate or refine the rules.

## Workflow
1. Determine the valve and comparison case (HIGH/EQUAL/LOW) based on tank levels.
2. Retrieve the delta vector for the specified valve and comparison case.
3. [reuse skill: delta-vector-application | when: valve-comparison-case | provides: parallel delta application]
4. Monitor for goal achievement or budget exhaustion.

## Verification
- Confirm delta-vector-application is triggered with correct valve and comparison case.
- Validate that all four tanks are updated in parallel with the delta vector.
- Ensure levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.
- Unresolved cases (e.g., V3 LOW/EQUAL, V1 HIGH) remain untested.
