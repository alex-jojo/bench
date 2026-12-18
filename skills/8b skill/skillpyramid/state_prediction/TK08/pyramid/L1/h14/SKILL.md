---
name: state-prediction-tk08-h14
description: |
  Skill: Valve Delta Rules from Trajectory H14 with Reuse
---

### Skill: Valve Delta Rules from Trajectory H14

#### **Supported Rules**
1. **V2 (B ↔ C):**
   - **HIGH (B > C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: delta vector [-1, +1, -1, 0]]
   - **LOW (B < C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 LOW | provides: delta vector [0, 0, +1, -1]]
   - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: delta vector [-1, -1, 0, 0]]

2. **V3 (C ↔ D):**
   - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: delta vector [-1, 0, -1, +1]]
   - **HIGH (C > D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 HIGH | provides: delta vector [0, 0, -1, +1]]
   - **EQUAL (C = D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: delta vector [0, 0, 0, 0]]

3. **V1 (A ↔ B):**
   - **HIGH (B > A):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: delta vector [0, +1, 0, 0]]
   - **EQUAL (B = A):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: delta vector [+1, -1, -1, 0]]
   - **LOW (B < A):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: delta vector [0, -1, 0, +1]]

#### **Observations**
- **Consistency:** Rules for V2 (HIGH) and V3 (LOW) are consistent across multiple steps.  
- **Inconsistencies:** Step 6 (V2 HIGH) and Step 7 (V3 LOW) deviate from expected deltas, possibly due to budget exhaustion or untested edge cases.  
- **Unresolved Cases:**  
  - V1's behavior in EQUAL or LOW cases (e.g., B = A or B < A) remains untested.  
  - V2's behavior in EQUAL cases (B = C) is untested.  
  - V3's behavior in HIGH (C > D) or EQUAL cases is untested.  

#### **Caveats**
- **Budget Limitation:** The reward of 0 indicates the trajectory exhausted its budget (7 steps), potentially limiting further exploration of edge cases.  
- **Ambiguity in Delta Application:** The instruction to apply the same vector to all four tanks introduces complexity, as non-connected tanks (e.g., A for V2) show changes in some steps.  

**Workflow**
1. Identify the valve and comparison case from the input.
2. Retrieve the corresponding delta vector via [reuse skill: valve-delta-vectors-for-comparison-cases].
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Clamp all values to ≥0.

**Inputs / Expected Context**
- Current water levels [A, B, C, D]
- Specified valve action (V1/V2/V3)
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks

**Verification**
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 LOW in H01, V2 HIGH in H04).

**Constraints / Guardrails**
- Only applies to specified comparison cases; untested cases (e.g., V2 EQUAL) are not supported.
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.
- Clamps negative values to zero.

**Output**
- Updated water levels [A, B, C, D] after applying the valve's delta vector.
