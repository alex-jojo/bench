

### Skill: Valve Impact Rules for Water Level Changes

**Supported Rules:**

1. **Valve V1 (A-B):**
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *Example: H01 Step 1*  
     *Before: [3,4,4,5] → After: [3,3,4,6]*  
   - **EQUAL (A = B):** `[1, -1, -1, 0]`  
     *Example: H01 Step 2*  
     *Before: [3,3,4,6] → After: [4,2,3,6]*  
   - **HIGH (A > B):** `[0, +1, 0, 0]`  
     *Example: H05 Step 2*  
     *Before: [7,4,3,6] → After: [7,5,3,6]*  

2. **Valve V2 (B-C):**
   - **LOW (B < C):** `[0, -1, +1, 0]`  
     *Example: H04 Step 2*  
     *Before: [4,9,1,10] → After: [4,8,1,10]*  
   - **EQUAL (B = C):** `[-1, 0, -1, 0]`  
     *Example: H02 Step 1*  
     *Before: [4,6,6,2] → After: [3,5,6,2]*  
   - **HIGH (B > C):** `[0, +1, -1, 0]`  
     *Example: H05 Step 3*  
     *Before: [7,5,3,6] → After: [6,6,2,6]*  

3. **Valve V3 (C-D):**
   - **LOW (C < D):** `[-1, 0, -1, +1]`  
     *Example: H05 Step 1*  
     *Before: [8,4,4,5] → After: [7,4,3,6]*  
   - **EQUAL (C = D):** `[1, 0, 0, 0]`  
     *Example: H03 Step 1*  
     *Before: [2,8,8,8] → After: [3,8,8,8]*  
   - **HIGH (C > D):** `[0, 0, +1, -1]`  
     *Example: H05 Step 6*  
     *Before: [6,6,1,6] → After: [6,6,1,6]*  

**Unresolved Cases:**  
- **Inconsistencies in Delta Vectors:** Some steps (e.g., H02 Step 2) show conflicting deltas, suggesting possible errors in examples or additional factors not captured by the rules.  
- **Non-Connected Tank Changes:** Valves occasionally affect non-connected tanks (e.g., V1 affecting D), which may require further validation.  

**Usage:**  
For any trajectory, determine the valve and comparison case, apply the corresponding delta vector to all four tanks, and clamp values to zero. This skill aligns with majority of observed cases but may need refinement for edge scenarios.