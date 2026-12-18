---
name: state-prediction-tk05-h13
description: |
  Skill: Valve Delta Rules from Trajectory H13 with Reused Delta Logic
---

### Skill: Valve Delta Rules from Trajectory H13

#### **Observed Rules**
1. **Valve V1 (A-B):**  
   - **Comparison: LOW (A < B)** → Delta: **[-1, 0, +1, 0]**  
     *Example:* Initial [3,4,6,5] → After V1: [2,4,7,5].  
     *Explanation:* A decreases by 1, C increases by 1 (others unchanged).

2. **Valve V2 (B-C):**  
   - **Comparison: LOW (B < C)** → Delta: **[+1, 0, +1, 0]**  
     *Example:* Initial [2,4,7,5] → After V2: [3,4,8,5].  
     *Explanation:* A and C increase by 1 (others unchanged).

3. **Valve V3 (C-D):**  
   - **Comparison: HIGH (C > D)** → Delta: **[0, -1, 0, -1]**  
     *Example:* Initial [4,4,9,5] → After V3: [4,3,9,4].  
     *Explanation:* B and D decrease by 1 (others unchanged).

#### **Unresolved Cases**
- **Valve V1:**  
  - No data for **EQUAL** (A = B) or **HIGH** (A > B).  
  - Hypotheses: Could involve symmetric adjustments (e.g., +1 to A, -1 to B) or zero changes, but **evidence rules out** non-observed patterns.

- **Valve V2:**  
  - No data for **EQUAL** (B = C) or **HIGH** (B > C).  
  - Hypotheses: Could involve negative deltas (e.g., -1 to B, -1 to C), but **evidence rules out** non-observed patterns.

- **Valve V3:**  
  - No data for **EQUAL** (C = D) or **LOW** (C < D).  
  - Hypotheses: Could involve positive deltas (e.g., +1 to C, +1 to D), but **evidence rules out** non-observed patterns.

#### **Key Observations**
- **All deltas apply to all four tanks** (per problem instructions), even if non-connected tanks are unchanged.  
- **No single step** in H13 reaches the goal [4,1,9,2], but the trajectory provides consistent delta rules for observed comparisons.  
- **Untested scenarios** (e.g., EQUAL comparisons) remain ambiguous and cannot be generalized from this instance.  

#### **Conclusion**
The trajectory establishes specific delta rules for V1, V2, and V3 under observed comparison cases. Other scenarios require further experimentation.

[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: standardized delta vectors for all four tanks]
