---
name: state-prediction-tk08-h05
description: |
  Skill: Valve Rule Inference from Trajectory H05 with Reuse of Delta Vectors
---

### Skill: Valve Rule Inference from Trajectory H05

**Supported Rules:**
- **Valve V1** (A & B):  
  - **HIGH** (A > B): [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: delta vector]  
  - **EQUAL** (A = B): **Unresolved** (no observed case).  
  - **LOW** (A < B): **Unresolved** (no observed case).  

- **Valve V2** (B & C):  
  - **HIGH** (B > C): [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: delta vector]  
  - **EQUAL** (B = C): **Unresolved** (no observed case).  
  - **LOW** (B < C): **Unresolved** (no observed case).  

- **Valve V3** (C & D):  
  - **LOW** (C < D): [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: delta vector]  
  - **EQUAL** (C = D): **Unresolved** (no observed case).  
  - **HIGH** (C > D): **Unresolved** (no observed case).  

**Observations:**  
- The delta vector is now sourced from the shared skill `valve-delta-vectors-for-comparison-cases` for resolved cases.  
- **Unresolved cases** (e.g., V1 LOW, V2 EQUAL/LOW, V3 EQUAL/HIGH) cannot be inferred from this trajectory.  
- The trajectory confirms that **valve actions are deterministic** based on comparison cases, but additional data is needed for full rule coverage.  

**Workflow**
1. Identify the valve and comparison case from the input.  
2. For resolved cases, retrieve the delta vector from `valve-delta-vectors-for-comparison-cases`.  
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])  
4. Clamp all values to ≥0.  
5. For unresolved cases, retain local handling as before.  

**Verification**
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 HIGH in H01, V2 HIGH in H04).  

**Constraints / Guardrails**
- Only applies to specified comparison cases; untested cases (e.g., V2 EQUAL) are not supported.  
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.  
- Clamps negative values to zero.  
- Unresolved cases require separate handling.  

**Output**
- Updated water levels [A, B, C, D] after applying the valve's delta vector, or local handling for unresolved cases.
