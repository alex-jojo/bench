---
name: state-prediction-tk02-h10
description: |
  Skill: Valve Delta Rules and Applicability with Reuse
---

### Skill: Valve Delta Rules and Applicability with Reuse

**Supported Rules:**
1. **V2 (B and C) when HIGH (B > C):**  
   - Delta vector: `[-1, 0, 0, 0]`  
   - *Example:* Trajectory `H10` step 1: B=6, C=4 → B > C → A decreases by 1, others unchanged.

2. **[reuse skill: valve-low-delta-v1-v2-v3 | when: V3 (C and D) LOW (C < D) | provides: [-1, 0, -1, 0]]**  
   - *Example:* Trajectory `H10` step 2: C=4, D=9 → C < D → A and C decrease by 1, others unchanged.

3. **[reuse skill: valve-low-delta-v1-v2-v3 | when: V1 (A and B) LOW (A < B) | provides: [+1, 0, 0, 0]]**  
   - *Example:* Trajectory `H10` step 3: A=5, B=6 → A < B → A increases by 1, others unchanged.

4. **[reuse skill: valve-low-delta-v1-v2-v3 | when: V2 (B and C) LOW (B < C) | provides: [-1, +1, 0, +1]]**  
   - *Example:* Trajectory `H10` step 4: B=4, C=5 → B < C → A decreases by 1, B increases by 1, D increases by 1.

5. **V1 (A and B) when EQUAL (A = B):**  
   - Delta vector: `[1, 0, 0, -1]`  
   - *Example:* Trajectory `H10` step 5: A=6, B=6 → A = B → A increases by 1, D decreases by 1.

**Unresolved Cases:**
- **V2 (B and C):**  
  - No data for comparison `EQUAL` or `LOW`.  
- **V3 (C and D):**  
  - No data for comparison `HIGH` or `EQUAL`.  
- **V1 (A and B):**  
  - No data for comparison `HIGH` or `LOW`.  

**Observations:**  
- The trajectory `H10` successfully reaches the goal via a sequence of valve openings, confirming the validity of the observed rules.  
- The delta vectors apply simultaneously to all four tanks, even for valves connected to only two.  
- Unresolved cases (e.g., V1 with HIGH/LOW) cannot be inferred from the given data.  

**Caveats:**  
- A single trajectory does not establish universal rules. Other scenarios may yield different deltas.  
- The delta for V1 in EQUAL case may not generalize to other instances.  

This skill is applicable only to the observed cases and must be extended cautiously to other scenarios.
