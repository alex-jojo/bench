---
name: state-prediction-tk08-h16
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (with comparison logic reuse)
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H16:**

1. **V2 (B-C Valve) when B == C (EQUAL):**  
   - **Changes:** `[A-1, B-1, C-0, D-0]`  
   - **Evidence:** Steps 1 and 3 show this pattern when B and C were equal.  

2. **V1 (A-B Valve) when A > B (HIGH):**  
   - **Changes:** `[A-0, B+1, C-0, D-0]`  
   - **Evidence:** Step 2 confirmed this when A (4) > B (2).  

3. **V3 (C-D Valve) when C < D (LOW):**  
   - **Changes:** `[A-1, B-0, C-1, D+1]`  
   - **Evidence:** Step 4 showed this when C (3) < D (10).  

**Untested Possibilities:**  
- Effects of V1 when A == B or A < B.  
- Effects of V2 when B > C (HIGH) or B < C (LOW).  
- Effects of V3 when C == D (EQUAL) or C > D (HIGH).  

**Unresolved Cases:**  
- The trajectory does not rule out alternative explanations for unobserved valve-comparison states. For example, V2’s behavior when B ≠ C remains untested.  

**Applicability:**  
- Apply the observed rules strictly for the tested comparison states. Avoid assuming effects for untested cases.  

**Note:** The budget was exhausted without reaching the goal, indicating the need to explore untested valve-comparison interactions in future steps.

## Workflow
1. [reuse skill: valve-comparison-logic | when: valve action triggered | provides: comparison state for valve tanks]
2. For the specified valve (V1, V2, or V3), apply the corresponding rule based on the comparison state:
   - If V1 (A-B) and comparison is HIGH (A > B): `[A-0, B+1, C-0, D-0]`
   - If V2 (B-C) and comparison is EQUAL (B == C): `[A-1, B-1, C-0, D-0]`
   - If V3 (C-D) and comparison is LOW (C < D): `[A-1, B-0, C-1, D+1]`
3. Apply changes to tank levels, ensuring no negative values (set to 0 if necessary).
