---
name: state-prediction-tk06-h03
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**
1. **V3 (C, D):**  
   - **EQUAL (C = D):** No change to C or D.  
   - **C > D:** C decreases by 1, D increases by 1.  
   - **D > C:** Unverified (no data).  

2. **V1 (A, B):**  
   - **A < B:** A decreases by 1, B remains unchanged.  
   - **A ≥ B:** Unverified (no data).  

3. **V2 (B, C):**  
   - **B > C:** No change to B or C.  
   - **B ≤ C:** Unverified (no data).  

**Applicability:**  
- **V3** is confirmed to affect C and D based on steps 1–2 (EQUAL) and 7 (C > D).  
- **V1** is confirmed to affect A and B based on steps 3–4 (A < B).  
- **V2** is confirmed to affect B and C based on step 6 (B > C).  

**Unresolved Cases:**  
- **V3 (D > C):** No data to infer changes.  
- **V1 (A ≥ B):** No data to infer changes.  
- **V2 (B ≤ C):** No data to infer changes.  

**Tested Possibility:**  
- **V3 (EQUAL):** Confirmed to have no effect (steps 1–2).  

**Untested Possibility:**  
- **V3 (D > C):** Could involve changes to C and D (e.g., D decreases by 1, C increases by 1), but no evidence.  

**Evidence:**  
- Trajectory ID "H03" confirms V3's behavior for EQUAL and C > D.  
- Trajectory ID "H03" confirms V1's behavior for A < B.  
- Trajectory ID "H03" confirms V2's behavior for B > C.  

**Conclusion:**  
The observed data supports the rules for V3 (EQUAL and C > D), V1 (A < B), and V2 (B > C). Unverified cases remain due to insufficient data.
