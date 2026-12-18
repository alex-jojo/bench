---
name: state-prediction-tk10-h06
description: |
  Skill: Valve Delta Rules with Delta Vector Reuse
---

### Skill: Valve Delta Rules with Delta Vector Reuse

**Supported Rules:**
- **V1 (A-B comparison):**
  - **LOW (A < B):** Δ = [0, -1, 0, +1]  
    *Example:* Initial [6,9,6,6] → After V1: [6,8,6,7] (A: 0, B: -1, D: +1).  
  - **EQUAL (A == B) and HIGH (A > B):** Unresolved (no observed cases).  

- **V2 (B-C comparison):**
  - **HIGH (B > C):** Δ = [+1, -1, 0, -1]  
    *Example:* Initial [6,8,6,6] → After V2: [7,7,6,5] (A: +1, B: -1, D: -1).  
  - **EQUAL (B == C) and LOW (B < C):** Unresolved (no observed cases).  

- **V3 (C-D comparison):**
  - **LOW (C < D):** Δ = [0, 0, 0, -1]  
    *Example:* Initial [6,8,6,7] → After V3: [6,8,6,6] (D: -1).  
  - **HIGH (C > D):** Δ = [0, +1, -1, 0]  
    *Example:* Initial [7,7,6,5] → After V3: [7,8,5,5] (B: +1, C: -1).  
  - **EQUAL (C == D):** Unresolved (no observed cases).  

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves (A-B, B-C, C-D) lack observed examples.  
- **V1's HIGH** and **V2's LOW/EQUAL** cases are not tested in the trajectory.  

**Observations:**  
- The trajectory confirms that valve actions affect all four tanks simultaneously, with deltas tied to the comparison of their assigned tanks.  
- **V3's HIGH** case (C > D) shows a unique pattern where B increases and C decreases, suggesting a balancing mechanism.  
- **V2's HIGH** case (B > C) involves a non-zero delta for A and D, indicating cross-tank dependencies.  

**Limitations:**  
- The absence of EQUAL comparisons prevents generalization of rules for equality scenarios.  
- No evidence confirms whether deltas for non-connected tanks (e.g., D during V1 opening) are consistent across all valve comparisons.  

**Workflow:**  
1. [reuse skill: delta-vector-application | when: valve-comparison delta application | provides: parallel delta application]  
2. Determine the valve and comparison case (HIGH/EQUAL/LOW) from the current state.  
3. Retrieve the delta vector for the specified valve and comparison case.  
4. Apply the delta to all four tanks simultaneously using the delta-vector-application skill.  

**Verification:**  
- Confirm all four tanks are updated with the delta vector.  
- Verify levels are clamped to zero if negative.  

**Constraints / Guardrails:**  
- Delta vectors must be explicitly defined for each valve-comparison pair.  
- Applies to all four tanks regardless of valve connections.  
- No partial updates; all deltas are applied at once.  
- Only use delta vectors defined in this skill's rules.
