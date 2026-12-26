

### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_LEFT:** Swap positions 1 and 3, move position 2 to position 3 (e.g., `[3,1,2,4,5,6]`).  
  - **BOTH_RIGHT:** Rearrange the first three positions as `[3,1,2]` (e.g., `[3,1,2,4,5,6]`).  
  - **SPLIT:** Not fully resolved, but some cases suggest swapping positions 2 and 6 (e.g., H02's second step).  

- **K2 (B):**  
  - **SPLIT:** Rotate left by one (e.g., `[2,3,4,5,6,1]`).  
  - **BOTH_RIGHT:** Swap positions 2 and 6 (e.g., H07's first step).  
  - **BOTH_LEFT:** Move position 4 to front, then positions 1, 2, 3 (e.g., `[4,1,2,3,5,6]`).  

- **K3 (R):**  
  - **BOTH_RIGHT:** Swap positions 4 and 5 (e.g., H03's second step).  
  - **BOTH_LEFT:** Swap positions 1 and 5 (e.g., H06's first step).  
  - **SPLIT:** Swap positions 4 and 6 (e.g., H07's fourth step).  

**Applicability:**  
- These rules apply when the two cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).  
- Use the branch-specific rearrangement for the chosen key.  

**Unresolved Cases:**  
- **K1 (G) SPLIT:** Limited evidence; further examples needed to confirm.  
- **K3 (R) SPLIT:** Confirmed in H07, but other cases (e.g., H05) may vary.  

**Trajectory Examples:**  
- **H01:** K2 SPLIT → left rotation (positions 1-6 → 2-1).  
- **H03:** K1 BOTH_RIGHT → `[3,1,2,4,5,6]`.  
- **H07:** K3 SPLIT → swap positions 4 and 6.  

**Note:** Always verify the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) before applying the rule.