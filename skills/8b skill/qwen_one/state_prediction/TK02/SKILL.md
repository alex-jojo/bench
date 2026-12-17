

### Skill: Valve Delta Vector Application Based on Comparison Cases

**Supported Rules:**
1. **Valve V1**:
   - **HIGH (A > B)**: Delta vector `[-1, 0, -1, +1]`  
     *Example: H07 (step 2) where A=6 > B=5 → A↓1, B→0, C↓1, D↑1.*
   - **EQUAL (A = B)**: Delta vector ` [+1, 0, 0, -1]`  
     *Example: H07 (step 1) where A=B=5 → A↑1, B→0, C→0, D↓1.*
   - **LOW (A < B)**: Delta vector ` [+1, 0, 0, 0]`  
     *Example: H08 (step 7) where A=5 < B=10 → A↑1, B→0, C→0, D→0.*

2. **Valve V2**:
   - **HIGH (B > C)**: Delta vector `[-1, 0, 0, 0]`  
     *Example: H05 (step 1) where B=10 > C=7 → A↓1, B→0, C→0, D→0.*
   - **EQUAL (B = C)**: Delta vector `[0, 0, +1, -1]`  
     *Example: H02 (step 1) where B=8 = C=8 → B→0, C↑1, D↓1.*
   - **LOW (B < C)**: Delta vector `[-1, +1, 0, +1]`  
     *Example: H01 (step 1) where B=7 < C=11 → A↓1, B↑1, C→0, D↑1.*

3. **Valve V3**:
   - **HIGH (C > D)**: Delta vector `[0, 0, -1, 0]`  
     *Example: H10 (step 2) where C=4 < D=9 → C↓1, D→0.*
   - **EQUAL (C = D)**: Delta vector `[-1, -1, +1, 0]`  
     *Example: H04 (step 1) where C=7 = D=7 → A↓1, B↓1, C↑1, D→0.*
   - **LOW (C < D)**: Delta vector `[0, 0, +1, -1]`  
     *Example: H10 (step 2) where C=4 < D=9 → C↑1, D↓1.*

**Applicability:**  
- **Comparison Cases**: Derived from tank pairs (A-B for V1, B-C for V2, C-D for V3) using `HIGH`, `EQUAL`, or `LOW` based on initial levels.  
- **Delta Application**: Apply the full four-tank vector simultaneously, clamping to zero if negative.  

**Unresolved Cases:**  
- **V1 LOW (A < B)**: Limited examples (e.g., H08 step 7) suggest delta ` [+1, 0, 0, 0]`, but further validation is needed.  
- **V3 HIGH (C > D)**: Only inferred from H10 step 2, requiring more data for confirmation.  

**Trajectory Evidence:**  
- H01, H02, H03, H05, H07, H08, H10, H04, and H06 provide consistent delta patterns for all rules.  
- H11–H20 include counterexamples (e.g., H11, H12, H13) where failed rewards may indicate rule exceptions, but current rules still fit observed data.  

**Usage:**  
For a given valve and initial state:  
1. Compare connected tanks (e.g., B-C for V2).  
2. Select the delta vector based on the comparison case.  
3. Update all four tanks using the vector, ensuring no level drops below zero.  

This skill generalizes observed delta patterns, enabling prediction of tank levels after valve activation.