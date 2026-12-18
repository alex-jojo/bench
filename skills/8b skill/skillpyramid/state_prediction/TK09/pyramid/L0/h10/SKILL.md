---
name: state-prediction-tk09-h10
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules**  
- **Valve V1 (A and B):**  
  - **Comparison: HIGH (A > B)** → Delta vector: `[0, -1, +1, +1]`  
    *Example:* Trajectory H10, step 2 (before: [9,5,2,5] → after: [9,4,3,6]).  
    *Explanation:* A remains unchanged, B decreases by 1, C and D each increase by 1.  

- **Valve V3 (C and D):**  
  - **Comparison: LOW (C < D)** → Delta vector: `[-1, 0, 0, +1]`  
    *Example:* Trajectory H10, step 1 (before: [10,5,2,4] → after: [9,5,2,5]).  
    *Explanation:* A decreases by 1, B unchanged, C unchanged, D increases by 1.  

**Unresolved Cases**  
- **Valve V1:**  
  - **EQUAL (A = B)** or **LOW (A < B)**: No observed data to infer deltas.  
- **Valve V3:**  
  - **EQUAL (C = D)** or **HIGH (C > D)**: No observed data to infer deltas.  

**Key Observations**  
- All changes occur simultaneously and apply to all four tanks, even if the valve only affects two.  
- The delta vectors for V1 and V3 are fixed per comparison case, but other cases remain untested.  

**Caveats**  
- A single trajectory cannot establish rules for all comparison cases.  
- The observed deltas for V1 and V3 may not generalize to other scenarios.
