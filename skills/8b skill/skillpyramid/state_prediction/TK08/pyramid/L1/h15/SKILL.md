---
name: state-prediction-tk08-h15
description: |
  Skill: Valve Delta Rules from Trajectory H15 with Reuse
---

### Skill: Valve Delta Rules from Trajectory H15

#### **Supported Rules**
1. **Valve V1**  
   - **Comparison LOW (A < B):**  
     [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: delta vector]  
     *Example:* Step 4: `[7,4,4,12] → [7,5,4,12]` (B increased by 1, D increased by 1).  
   - **Comparison HIGH (A > B):**  
     [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: delta vector]  
     *Example:* Step 7: `[5,6,2,13] → [5,5,2,14]` (B decreased by 1, D increased by 1).  
   - **Comparison EQUAL (A = B):**  
     [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: delta vector]  
     *Example:* Step 8: `[5,5,2,14] → [6,4,1,14]` (A increased by 1, B decreased by 1, C decreased by 1).  

2. **Valve V2**  
   - **Comparison HIGH (B > C):**  
     [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: delta vector]  
     *Example:* Step 6: `[6,5,3,13] → [5,6,2,13]` (A decreased by 1, B increased by 1, C decreased by 1).  

3. **Valve V3**  
   - **Comparison LOW (C < D):**  
     [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: delta vector]  
     *Example:* Steps 1–3 and 5: `[10,4,7,9] → [9,4,6,10]` (A and C decreased by 1, D increased by 1).  

#### **Unresolved Cases**
- **Valve V3:**  
  - **Comparison HIGH (C > D):** No data available.  
  - **Comparison EQUAL (C = D):** No data available.  
- **Valve V2:**  
  - **Comparison LOW (B < C):** No data available.  
  - **Comparison EQUAL (B = C):** No data available.  
- **Valve V1:**  
  - **Comparison EQUAL (A = B):** Delta includes unexpected changes to C, suggesting potential edge cases or missing rules.  

#### **Observations**
- All deltas apply to **all four tanks** simultaneously, regardless of the valve's connection.  
- The delta for a valve depends on the **comparison between its connected tanks** (e.g., V1 compares A and B, V2 compares B and C, V3 compares C and D).  
- The trajectory confirms that **only the specified valve is active**, and changes are applied **simultaneously** to all tanks.  

#### **Key Limitations**
- No evidence supports rules for **HIGH/EQUAL comparisons** for V2 or V3.  
- The delta for **V1's EQUAL case** includes an unexplained change to C, suggesting potential edge cases or missing rules.
