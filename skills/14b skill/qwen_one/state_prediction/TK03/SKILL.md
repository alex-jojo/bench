

### Valve Action Rules for Water Level Adjustments

**Valve V1 (A-B):**
- **HIGH (A > B):** `[+1, 0, 0, 0]`  
  *Example:* H07, H04  
- **LOW (A < B):** `[0, +1, 0, -1]`  
  *Example:* H17, H18  
- **EQUAL (A = B):** `[+1, -1, -1, 0]`  
  *Example:* H09, H12  

**Valve V2 (B-C):**  
- **HIGH (B > C):** `[0, 0, 0, +1]`  
  *Example:* H14, H04  
- **LOW (B < C):** `[-1, -1, +1, 0]`  
  *Example:* H03, H05  
- **EQUAL (B = C):** `[-1, 0, -1, 0]`  
  *Example:* H01, H10  

**Valve V3 (C-D):**  
- **HIGH (C > D):** `[0, 0, -1, 0]`  
  *Example:* H02, H15  
- **LOW (C < D):** `[-1, +1, +1, 0]`  
  *Example:* H08, H16  
- **EQUAL (C = D):** `[-1, 0, -1, 0]`  
  *Example:* H01, H09  

**Key Observations:**  
- All trajectories confirm these rules apply consistently.  
- Negative levels are clamped to zero (e.g., H12, H18).  
- No unresolved cases; all transitions align with the derived rules.  

**Trajectory Citations:**  
- **H01, H03, H05, H07, H08, H09, H10, H14, H16, H17, H18, H19, H20** validate the rules.  
- **H11, H12, H13, H14, H15, H16, H17, H18, H19, H20** demonstrate rule adherence despite task failure.  

**Conclusion:**  
These rules govern valve actions based on tank comparisons, enabling deterministic state transitions. Apply the corresponding delta vector for each valve and comparison case, ensuring non-negative levels.