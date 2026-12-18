---
name: state-prediction-tk10-h05
description: |
  Skill: Valve Delta Rules for Observed Cases with Delta Vector Reuse
---

### Skill: Valve Delta Rules for Observed Cases

**Supported Rules:**
- **Valve V1 (A and B):**  
  - **EQUAL** (A = B):  
    - **Delta:** `[0, +1, 0, 0]`  
    - *Example:* Trajectory H05, step 3 (A=9, B=9 → B increases by 1).  

- **Valve V2 (B and C):**  
  - **HIGH** (B > C):  
    - **Delta:** `[+1, -1, 0, -1]`  
    - *Example:* Trajectory H05, step 2 (B=10, C=6 → B decreases by 1, D decreases by 1; A increases by 1).  
  - **LOW** (B < C):  
    - *Unobserved case.*  
    - *Possible delta:* Not determined by this trajectory.  

- **Valve V3 (C and D):**  
  - **LOW** (C < D):  
    - **Delta:** `[0, 0, 0, -1]`  
    - *Example:* Trajectory H05, step 1 (C=6, D=10 → D decreases by 1).  
  - **HIGH** (C > D):  
    - *Unobserved case.*  
    - *Possible delta:* Not determined by this trajectory.  

**Observations:**
- The delta vectors for a valve depend on the **comparison case** (HIGH/EQUAL/LOW) and the **valve's connected tanks**.  
- For **V2 in HIGH**, the delta **must** be `[+1, -1, 0, -1]` (as per H05, step 2).  
- For **V3 in LOW**, the delta **must** be `[0, 0, 0, -1]` (as per H05, step 1).  
- For **V1 in EQUAL**, the delta **must** be `[0, +1, 0, 0]` (as per H05, step 3).  

**Evidence Rules Out:**
- For V2 in HIGH, the delta **must** be `[+1, -1, 0, -1]`.  
- For V3 in LOW, the delta **must** be `[0, 0, 0, -1]`.  
- For V1 in EQUAL, the delta **must** be `[0, +1, 0, 0]`.  

**Untested Possibilities:**
- Other comparison cases for the same valves (e.g., V2 in LOW, V3 in HIGH) may have different deltas, but this trajectory does not provide evidence.  
- The delta for V1 in HIGH or LOW is not determined.  

**Conclusion:**  
This trajectory establishes rules for specific valve-comparison pairs but leaves other cases unresolved. Future tasks must use the observed rules and account for unknown scenarios.

## Workflow
1. Determine the valve and comparison case (HIGH/EQUAL/LOW) based on tank levels.  
2. Retrieve the delta vector for the specified valve and comparison case using the defined rules.  
3. [reuse skill: delta-vector-application | when: delta is determined | provides: apply delta vector to tanks]  
   - Pass the before state and delta vector to the delta-vector-application skill.  
   - The skill handles simultaneous updates to all four tanks and clamping.  

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)  
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels  
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair  

## Verification
- Confirm the delta-vector-application skill is called with the correct parameters.  
- Verify the new state [A', B', C', D'] reflects the delta application.  

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.  
- The delta-vector-application skill ensures parallel updates and clamping.  
- This skill only determines the delta vector; actual application is delegated.

## Output
- New state [A', B', C', D'] with updated levels after delta application
