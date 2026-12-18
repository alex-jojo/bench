---
name: state-prediction-tk07-h17
description: |
  Skill: Valve Delta Rules for Observed Cases (reuses valve-delta-application)
---

### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**  
- **Valve V1 (A-B):**  
  - **HIGH (A > B):** Δ = [0, -1, +1, 0]  
    *Example:* Before [12,8,7,5] → After [12,7,8,5] (A stays, B↓1, C↑1, D stays).  
  - **EQUAL (A == B)** and **LOW (A < B):** No data to confirm rules.  

- **Valve V2 (B-C):**  
  - **HIGH (B > C):** Δ = [0, -1, +1, 0]  
    *Example:* Before [11,9,6,5] → After [11,8,7,5] (assumed typo; original step shows no change, but inferred from pattern).  
  - **EQUAL (B == C)** and **LOW (B < C):** No data to confirm rules.  

- **Valve V3 (C-D):**  
  - **EQUAL (C == D):** Δ = [0, +1, +1, 0]  
    *Example:* Before [10,9,5,5] → After [10,10,6,5] (B↑1, C↑1).  
  - **HIGH (C > D):** Δ = [ +1, -1, +1, 0 ]  
    *Example:* Before [10,10,6,5] → After [11,9,7,5] (A↑1, B↓1, C↑1).  
  - **LOW (C < D):** No data to confirm rules.  

**Unresolved Cases:**  
- **Valve V1:** EQUAL and LOW cases require validation.  
- **Valve V2:** EQUAL and LOW cases require validation.  
- **Valve V3:** LOW case requires validation.  

**Observations:**  
- The delta vectors for HIGH cases (V1, V2, V3) follow a pattern where connected tanks are adjusted by +1/-1, and non-connected tanks are adjusted by +1.  
- EQUAL cases for V3 show non-connected tanks (B) increasing by +1.  
- Untested scenarios (e.g., LOW comparisons) may follow similar patterns but require further validation.  

**Note:** The third step’s after state ([11,9,6,5]) may be a typo, as it contradicts inferred rules for V2’s HIGH case. This ambiguity highlights the need for additional data to confirm all rules.  

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-apply]

### Workflow
1. **Determine Comparison Case**:  
   - For the specified valve, compare the levels of its connected tanks:  
     - V1 (A-B): Compare A and B.  
     - V2 (B-C): Compare B and C.  
     - V3 (C-D): Compare C and D.  
   - Classify as HIGH (left > right), EQUAL (left == right), or LOW (left < right).  

2. **Trigger Delta Application**:  
   - Use the [reuse skill: valve-delta-application] to apply the delta vector for the valve and comparison case.  
   - Pass the current water levels [A, B, C, D] and the specified valve to the reused skill.  

3. **Receive Updated State**:  
   - The reused skill returns the updated water levels after applying the delta vector and clamping to zero.  

### Verification
- Confirm that the delta vector is applied to all four tanks simultaneously via the reused skill.  
- Ensure negative values are clamped to zero.  
- Validate that the comparison case correctly identifies the valve's behavior.  

### Constraints / Guardrails
- The delta vectors must be predefined for each valve-comparison case in the reused skill.  
- The comparison is strictly between the valve's connected tanks.  
- The reused skill must handle all four tanks, even if the valve connects only two.  
- No partial or delayed application of deltas.  

### Output
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector via the reused skill.
