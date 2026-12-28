---
name: state-prediction-tk07-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory "H12", the following rules are supported:  

1. **Valve V1**:  
   - **Comparison LOW (A < B)**: Delta vector `[0, -1, 0, 0]` (B decreases by 1).  
   - **Comparison EQUAL (A = B)**: Delta vector `[+1, +1, 0, -1]` (A and B increase by 1, D decreases by 1).  

2. **Valve V2**:  
   - **Comparison EQUAL (B = C)**: Delta vector `[-1, -1, 0, +1]` (A and B decrease by 1, D increases by 1).  
   - **Comparison LOW (B < C)**: Delta vector `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  

3. **Valve V3**:  
   - **Comparison LOW (C < D)**: Delta vector `[0, -1, 0, 0]` (B decreases by 1).  

**Unresolved Cases**:  
- **V1**: No data for **HIGH (A > B)**.  
- **V2**: No data for **HIGH (B > C)**.  
- **V3**: No data for **HIGH (C > D)** or **EQUAL (C = D)**.  

**Evidence**:  
- Step 1 (V2, EQUAL): `[6,6,6,10] → [5,6,6,11]` confirms V2's EQUAL delta.  
- Step 2 (V1, LOW): `[5,6,6,11] → [5,5,6,11]` confirms V1's LOW delta.  
- Step 3 (V1, EQUAL): `[5,5,6,11] → [6,6,6,10]` confirms V1's EQUAL delta.  
- Step 4 (V3, LOW): `[6,6,6,10] → [6,5,6,10]` confirms V3's LOW delta.  
- Step 5 (V2, LOW): `[6,5,6,10] → [5,6,5,10]` confirms V2's LOW delta.  

**Untested Possibilities**:  
- **V1 HIGH**: Could result in A or B increasing, or D changing.  
- **V2 HIGH**: Might alter A/B or C/D differently.  
- **V3 HIGH/EQUAL**: May affect B or D in ways not observed.  

**Conclusion**: The rules derived from the trajectory are consistent for the observed cases but require further data to validate other comparison scenarios.
