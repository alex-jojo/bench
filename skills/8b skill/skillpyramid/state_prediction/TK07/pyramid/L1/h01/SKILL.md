---
name: state-prediction-tk07-h01
description: |
  Skill: Valve Delta Rules from Trajectory H01 (reusing valve-delta-application)
---

### Skill: Valve Delta Rules from Trajectory H01

**Established Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** Δ = [0, -1, +1, 0]  
    *(Example: Step 3: [8,7,8,10] → [8,6,9,10])*  
  - **EQUAL (A = B):** Δ = [1, 1, 0, -1]  
    *(Example: Step 5: [7,7,8,10] → [8,8,8,9])*  
- **V2 (B-C):**
  - **EQUAL (B = C):** Δ = [-1, 0, 0, +1]  
    *(Example: Step 1: [9,8,8,9] → [8,8,8,10])*  
  - **LOW (B < C):** Δ = [0, 0, 0, 0]  
    *(Example: Step 4: [7,7,8,10] → [7,7,8,10])*  
- **V3 (C-D):**
  - **LOW (C < D):** Δ = [0, -1, 0, 0]  
    *(Example: Step 2: [8,8,8,10] → [8,7,8,10])*  

**Unresolved Cases:**
- **V1 (LOW):** No evidence for A < B.  
- **V2 (HIGH):** No evidence for B > C.  
- **V3 (EQUAL/HIGH):** No evidence for C = D or C > D.  

**Key Observations:**
- The delta vectors apply to **all four tanks** simultaneously, even if the valve connects only two.  
- **D tank** is affected by V2 (EQUAL) and V3 (LOW), suggesting it may have special rules.  
- The trajectory succeeds (reward = 1), confirming the rules are consistent with the steps.  

**Untested Possibilities:**
- Other comparison cases (e.g., V2 HIGH, V3 EQUAL) may have different deltas, but the trajectory does not provide evidence.  
- The delta for V1 LOW (A < B) could be [0, +1, -1, 0], but this is speculative.  

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-application]

**Workflow**
1. **Identify Valve and Comparison Case**:  
   - For the specified valve (V1, V2, or V3), compare connected tanks (A-B, B-C, or C-D) to determine HIGH/EQUAL/LOW.  
2. **Retrieve Delta Vector**:  
   - Use the predefined delta vectors for the valve and comparison case (e.g., V1-HIGH: [0, -1, +1, 0]).  
3. **Apply via Shared Method**:  
   - Delegate delta application to the `valve-delta-application` skill, which handles simultaneous updates and clamping.  

**Verification**  
- Confirm delta vectors match specified rules.  
- Ensure the shared method correctly applies deltas and clamps values.  

**Constraints / Guardrails**  
- Only use delta vectors defined in this skill for the specified cases.  
- The shared method enforces simultaneous updates and zero-clamping.
