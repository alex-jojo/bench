---
name: state-prediction-tk07-h03
description: |
  Skill: Valve Delta Rules with Reuse of Delta Application
---

### Skill: Valve Delta Rules with Reuse of Delta Application

**Rules Derived from Trajectory H03:**

1. **Valve V1 (A-B):**
   - **HIGH (A < B):**  
     Δ = [0, -1, 0, 0]  
     *Example:* When A=2, B=9 (A < B), B decreases by 1 (→ B=8).
   - **LOW (A > B):**  
     Δ = [-1, 0, 0, 0]  
     *Untested (not observed in trajectory).*

2. **Valve V2 (B-C):**
   - **HIGH (B > C):**  
     Δ = [0, 0, -1, 0]  
     *Example:* When B=10, C=9 (B > C), C decreases by 1 (→ C=8).
   - **LOW (B < C):**  
     Δ = [0, -1, 0, 0]  
     *Example:* When B=9, C=6 (B < C), B decreases by 1 (→ B=8).
   - **EQUAL:**  
     *Untested (not observed in trajectory).*

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):**  
     Δ = [0, +1, +1, 0]  
     *Example:* When C=8, D=8 (C = D), B and C increase by 1 (→ B=10, C=9).
   - **LOW (C < D):**  
     Δ = [0, -1, -1, 0]  
     *Example:* When C=7, D=8 (C < D), B and C decrease by 1 (→ B=9, C=6).
   - **HIGH (C > D):**  
     *Untested (not observed in trajectory).*

**Key Observations:**
- The delta vector is applied to **all four tanks** simultaneously, even if the valve connects only two. For example, V3's delta affects B and C, not D.
- **Comparison cases** are determined by the **connected tanks** (e.g., V3 checks C vs D).
- **Unresolved cases** include:
  - V1 with EQUAL (A = B).
  - V2 with EQUAL (B = C).
  - V3 with HIGH (C > D).
- The trajectory **successfully reaches the goal** using these rules, confirming their validity for observed cases. However, **other scenarios remain untested** and could vary.

### Workflow
[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-application]

1. **Determine Comparison Case**:  
   - For the specified valve, compare the levels of its connected tanks (A-B for V1, B-C for V2, C-D for V3).  
   - Classify as HIGH (left > right), EQUAL (left == right), or LOW (left < right).  

2. **Select Delta Vector**:  
   - Use the predefined delta vectors for the valve and comparison case (e.g., V1-HIGH: [0, -1, +1, 0]).  

3. **Apply Delta via Reuse**:  
   - Delegate delta application to the `valve-delta-application` skill using the selected delta vector and current tank levels.  

**Verification**  
- Confirm that the delta vector is applied to all four tanks simultaneously through the reused skill.  
- Ensure negative values are clamped to zero.  
- Validate that the comparison case correctly identifies the valve's behavior.  

**Constraints / Guardrails**  
- The delta vectors must be predefined for each valve-comparison case.  
- The comparison is strictly between the valve's connected tanks.  
- The delta vector must apply to all four tanks, even if the valve connects only two.  
- No partial or delayed application of deltas.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.
