---
name: state-prediction-tk06-h11
description: |
  Skill: Valve Rule Inference from Trajectory H11 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H11

**Supported Rules:**
1. **V1 (A & B):**
   - **HIGH (A > B):** Δ = [ +1, 0, 0, 0 ] (A increases by 1, B unchanged).
   - **EQUAL (A == B):** Δ = [ 0, -1, 0, 0 ] (B decreases by 1, A unchanged).
   - **LOW (A < B):** Unobserved (no data).

2. **V2 (B & C):**
   - **HIGH (B > C):** Δ = [ 0, 0, +1, -1 ] (C increases by 1, D decreases by 1).
   - **EQUAL/LOW:** Unobserved.

3. **V3 (C & D):**
   - **HIGH (C > D):** Δ = [ 0, +1, -1, +1 ] (B increases by 1, C decreases by 1, D increases by 1).
   - **EQUAL/LOW:** Unobserved.

**Observations:**
- Trajectory H11 shows **V1** and **V2**/**V3** actions with consistent delta patterns for **HIGH** comparisons. 
- **V1**'s **EQUAL** case is confirmed by the third step (B decreased by 1 when A == B).
- **V2** and **V3**'s **HIGH** cases are validated by their respective steps.
- **LOW** comparisons for all valves remain untested. 
- The final goal [11,7,2,4] was not achieved, indicating possible insufficient steps or conflicting rules. 

**Applicability:** Rules apply only to observed comparison cases. Unseen scenarios require further testing.

## Workflow
1. **Determine Valve and Comparison Case**: Identify the valve (V1/V2/V3) and its comparison case (HIGH/EQUAL/LOW) based on tank levels.
   - Use [reuse skill: apply-delta-vector-based-on-comparison | when: valve comparison case determined | provides: delta vector application]
   
2. **Apply Delta Vector**:
   - Fetch the delta vector from the shared skill based on the valve and comparison case.
   - Calculate new levels: `max(0, before[i] + delta[i])` for all tanks simultaneously.

## Verification
- Confirm delta vector is fetched and applied via the shared skill.
- Ensure no tank level drops below zero (clamped to zero).
- Validate delta matches expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires the shared skill to define delta vectors for each valve and comparison case.
- Assumes comparison case is correctly determined.
- Does not handle untested cases (e.g., V2 EQUAL) as they may have undefined deltas.
