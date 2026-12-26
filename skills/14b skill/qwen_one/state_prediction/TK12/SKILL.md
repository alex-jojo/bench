

### Skill: Valve Action Rules for Water Level Changes

**Rules for Valve Actions Based on Comparison Cases:**

1. **V1 (A-B):**
   - **HIGH (A > B):** `[ -1, 0, +1, -1 ]`  
     *Example: H03, H10*  
   - **LOW (A < B):** `[ -1, 0, +1, 0 ]`  
     *Example: H01, H05*  
   - **EQUAL (A = B):** `[ -1, 0, 0, 0 ]`  
     *Example: H02*  

2. **V2 (B-C):**
   - **HIGH (B > C):** `[ +1, -1, 0, -1 ]`  
     *Example: H02, H06*  
   - **LOW (B < C):** `[ 0, 0, +1, -1 ]`  
     *Example: H04, H08*  
   - **EQUAL (B = C):** `[ 0, 0, +1, 0 ]`  
     *Example: H01*  

3. **V3 (C-D):**
   - **HIGH (C > D):** `[ 0, +1, -1, 0 ]`  
     *Example: H04, H05*  
   - **LOW (C < D):** `[ 0, +1, -1, 0 ]`  
     *Example: H03, H08*  
   - **EQUAL (C = D):** `[ 0, 0, +1, 0 ]`  
     *Example: H01, H07*  

**Applicability:**  
- These rules apply to the comparison between the two tanks assigned to each valve (V1: A vs B, V2: B vs C, V3: C vs D).  
- The changes are applied simultaneously to all four tanks, clamped to non-negative values.  

**Unresolved Cases:**  
- **H03** (V2 HIGH): The observed delta `[0, -1, +1, -2]` contradicts the rule `[+1, -1, 0, -1]`. This may indicate an error in the trajectory or an exception not captured by the rules.  
- **H11-H20** (reward 0): These trajectories do not align with the rules, suggesting either budget exhaustion or unmodeled edge cases (e.g., tank levels near zero).  

**Citations:**  
- H01, H02, H03, H04, H05, H06, H08, H10 (examples validating rules).  
- H11-H20 (unresolved cases with reward 0).  

**Note:** The rules are derived from consistent patterns in successful trajectories. Inconsistent cases (e.g., H03) may require further analysis or constraints not explicitly modeled here.