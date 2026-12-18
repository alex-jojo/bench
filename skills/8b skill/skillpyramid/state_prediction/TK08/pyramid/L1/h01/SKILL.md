---
name: state-prediction-tk08-h01
description: |
  Skill: Valve Delta Rules and Applicability with Reuse
---

### Skill: Valve Delta Rules and Applicability

**Supported Rules:**
- **V1 (A & B):**
  - **LOW (A < B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: [0,-1,0,+1]]  
    *Example:* H01 Step 1 (A=3, B=4 → [3,3,4,6]).
  - **EQUAL (A = B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: [+1,-1,-1,0]]  
    *Example:* H01 Step 2 (A=3, B=3 → [4,2,3,6]).
  - **HIGH (A > B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: [0,+1,0,0]]  
    *Example:* H01 Step 3 (A=4, B=2 → [4,3,3,6]).

- **V2 (B & C):**
  - **HIGH (B > C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: [-1,+1,-1,0]]  
    *Example:* H01 Step 5 (B=3, C=2 → [2,4,1,7]).
  - **LOW (B < C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 LOW | provides: [+1,-1,+1,0]]  
    *Example:* H04 Step 6 (B=2, C=3 → [3,1,4,7]).
  - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: [-1,-1,0,0]]  
    *Example:* H04 Step 7 (B=6, C=6 → [5,5,6,2]).

- **V3 (C & D):**
  - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: [-1,0,-1,+1]]  
    *Example:* H01 Step 4 (C=3, D=6 → [3,3,2,7]).
  - **EQUAL (C = D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: [+1,0,0,0]]  
    *Example:* H04 Step 8 (C=4, D=4 → [8,4,5,4]).
  - **HIGH (C > D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 HIGH | provides: [-1,0,0,-1]]  
    *Example:* H04 Step 9 (C=5, D=3 → [6,4,4,2]).

**Key Observations:**
- **All deltas apply to all four tanks** simultaneously, even those not directly connected to the valve.  
- **Comparison cases** are determined by the valve's connected tanks (e.g., V1 compares A & B, V2 compares B & C, V3 compares C & D).
- **All comparison cases are now fully resolved** through reuse of the standardized delta vectors.

**Evidence-Based Constraints:**
- The trajectory confirms that **V1's LOW/EQUAL/HIGH**, **V2's HIGH/LOW/EQUAL**, and **V3's LOW/EQUAL/HIGH** deltas are consistent with the shared skill.
- **All deltas are applied simultaneously** and **clamped to ≥0** (e.g., no negative values in final states).

**Output**
- Updated water levels [A, B, C, D] after applying the valve's delta vector.
