---
name: state-prediction-tk02-h04
description: |
  Skill: Valve Delta Rules and Comparison Cases with Reuse
---

### Skill: Valve Delta Rules and Comparison Cases

**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **Comparison Case: LOW (A < B)** → [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [+1, 0, 0, 0]]  
     *Example: Step 2 (before [1,7,8,7] → after [2,7,8,7])*  
   - **Comparison Case: HIGH (A > B)** → Delta: `[-1, 0, 0, 0]`  
     *Unobserved in trajectory, but implied by symmetry.*  
   - **Comparison Case: EQUAL (A = B)** → Delta: `[0, 0, 0, 0]`  
     *Unobserved in trajectory, but implied by symmetry.*

2. **Valve V2 (B-C):**  
   - **Comparison Case: LOW (B < C)** → [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1, +1, 0, +1]]  
     *Example: Step 5 (before [0,7,9,8] → after [0,8,9,9])*  
     *Note: Step 3 (before [2,7,8,7] → after [1,8,8,8]) appears inconsistent, suggesting possible edge cases or untested scenarios.*  
   - **Comparison Case: HIGH (B > C)** → Delta: `[0, -1, 0, -1]`  
     *Unobserved in trajectory, but implied by symmetry.*  
   - **Comparison Case: EQUAL (B = C)** → Delta: `[0, 0, 0, 0]`  
     *Unobserved in trajectory, but implied by symmetry.*

3. **Valve V3 (C-D):**  
   - **Comparison Case: LOW (C < D)** → [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1, 0, -1, 0]]  
     *Unobserved in trajectory, but implied by symmetry.*  
   - **Comparison Case: EQUAL (C = D)** → Delta: `[-1, -1, +1, 0]`  
     *Example: Step 1 (before [2,8,7,7] → after [1,7,8,7])*  
     *Step 4 (before [1,8,8,8] → after [0,7,9,8]) confirms consistency.*  
   - **Comparison Case: HIGH (C > D)** → Delta: `[-1, -1, 0, +1]`  
     *Unobserved in trajectory, but implied by symmetry.*

**Unresolved Cases:**  
- **Valve V2 in LOW case (Step 3):** The delta `[-1, +1, 0, +1]` conflicts with the rule `[-1, +1, 0, +1]`. This inconsistency suggests either an untested scenario (e.g., A and D levels influence the delta) or a data anomaly.  
- **Valve V2 in HIGH case:** No observed examples to validate the implied rule.  
- **Valve V1 in HIGH/EQUAL cases:** No observed examples to validate rules.  

**Observations:**  
- The trajectory confirms consistent delta vectors for V3 in EQUAL and V1 in LOW.  
- V2 in LOW shows partial consistency but requires further testing.  
- All deltas are applied to all four tanks, even if non-connected tanks are not logically affected.  

**Caveats:**  
- The skill assumes symmetry for unobserved cases (e.g., HIGH/LOW for other valves).  
- Step 3’s V2 delta may reflect an edge case or error, requiring validation.  

**Verification:**  
- Confirm deltas match observed examples in trajectory data  
- Ensure all four tanks receive the full delta vector simultaneously  

**Constraints / Guardrails:**  
- Only valid for LOW comparison cases  
- Deltas are fixed and do not vary with tank values  
- Non-connected tanks receive full delta vector  

**Output:**  
- Updated tank levels [A, B, C, D] after applying valve-specific LOW deltas
