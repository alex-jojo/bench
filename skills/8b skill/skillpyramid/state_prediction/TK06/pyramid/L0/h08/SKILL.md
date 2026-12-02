---
name: state-prediction-tk06-h08
description: |
  Skill: Valve Effect Rules Based on Comparison
---

### Skill: Valve Effect Rules Based on Comparison

#### **Supported Rules**
1. **Valve V2 (B and C):**
   - **LOW (B < C):**  
     - **A** increases by 1, **B** unchanged, **C** decreases by 1, **D** decreases by 1.  
     *(Observed in step 1: [4,2,3,9] → [5,2,2,8])*  
   - **EQUAL (B = C):**  
     - **A** increases by 1, **B** and **C** unchanged, **D** unchanged.  
     *(Observed in step 2: [5,2,2,8] → [6,2,2,8])*  
   - **HIGH (B > C):**  
     - **C** increases by 1, **D** decreases by 1, **A** unchanged.  
     *(Observed in step 4: [7,2,1,9] → [7,2,2,8])*  

2. **Valve V1 (A and B):**  
   - **HIGH (A > B):**  
     - **A** increases by 1, **B** unchanged, **C** decreases by 1, **D** increases by 1.  
     *(Observed in steps 3, 6, 7: e.g., [6,2,2,8] → [7,2,1,9])*  

3. **Valve V3 (C and D):**  
   - **LOW (C < D):**  
     - **D** decreases by 1, **B** increases by 1, **A** and **C** unchanged.  
     *(Observed in step 5: [7,2,2,8] → [7,3,2,7])*  

#### **Unresolved Cases**
- **Valve V1:**  
  - **EQUAL (A = B)** and **LOW (A < B)** cases are untested.  
  - **Possibility:** Could involve different adjustments (e.g., C or D changes).  
- **Valve V3:**  
  - **EQUAL (C = D)** and **HIGH (C > D)** cases are untested.  
  - **Possibility:** Might involve symmetric adjustments (e.g., C increases, D decreases).  
- **Valve V2:**  
  - **No additional cases** to confirm edge behavior (e.g., overflow or zero limits).  

#### **Key Observations**
- All changes occur **simultaneously** and are **bounded** (no negative values).  
- **Valve V1** and **V3** exhibit **asymmetric effects** on non-connected tanks (e.g., V1 affects D, V3 affects B).  
- **Valve V2** uniquely affects **A** and **D** during LOW/EQUAL comparisons.  

#### **Applicability**
- Rules apply **only** to the observed comparison cases in the trajectory.  
- **Untested cases** may require further validation with additional data.  

#### **Example Trajectory (H08)**  
- **Step 1 (V2, LOW):** [4,2,3,9] → [5,2,2,8] (A+1, C-1, D-1).  
- **Step 7 (V1, HIGH):** [8,3,1,8] → [9,3,0,9] (A+1, C-1, D+1).  
- **Step 5 (V3, LOW):** [7,2,2,8] → [7,3,2,7] (D-1, B+1).  

This skill captures the observed patterns and highlights unresolved cases for future tasks.
