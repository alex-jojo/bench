---
name: state-prediction-tk02-h03
description: |
  Skill: Valve Delta Rules from Trajectory H03 with reuse of shared delta vectors
---

### Skill: Valve Delta Rules from Trajectory H03

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [1,0,0,0]]  
    *Example:* Step 3 (before [6,7,7,11] → after [7,7,7,11]).  
  - **Unresolved:** No data for HIGH (A > B) or EQUAL (A = B).

- **V2 (B-C):**  
  - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1,+1,0,+1]]  
    *Examples:* Steps 1–2 (before [8,5,7,9] → [7,6,7,10]; [7,6,7,10] → [6,7,7,11]).  
  - **HIGH (B > C):** Δ = [-1, 0, 0, 0]  
    *Example:* Step 6 (before [5,7,5,11] → [4,7,5,11]).  
  - **Unresolved:** No data for EQUAL (B = C).

- **V3 (C-D):**  
  - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1,0,-1,0]]  
    *Examples:* Steps 4–5–7 (before [7,7,7,11] → [6,7,6,11]; [6,7,6,11] → [5,7,5,11]; [4,7,5,11] → [3,7,4,11]).  
  - **Unresolved:** No data for HIGH (C > D) or EQUAL (C = D).

**Unresolved Cases:**  
- All valves have untested rules for EQUAL comparisons.  
- No evidence confirms whether deltas for EQUAL cases follow patterns (e.g., zero changes or symmetric adjustments).  

**Key Observations:**  
- The trajectory shows consistent delta vectors for observed cases (e.g., V2’s LOW and HIGH).  
- The goal was achieved within the budget, validating the rules used in the steps.  
- No contradictions in the data, but other scenarios (EQUAL comparisons) remain untested.  

**Example Evidence:**  
- Step 3 (V1, LOW): A increased by 1, others unchanged.  
- Step 6 (V2, HIGH): A decreased by 1, B and C unchanged.  
- Step 7 (V3, LOW): A and C decreased by 1, others unchanged.  

This skill applies to the specific rules derived from H03 and does not generalize to untested cases.
