

**Skill: Valve Impact Rules Based on Tank Comparisons**  
For each valve, determine the comparison between its two assigned tanks (e.g., V1: A and B). Apply the following rules:  

- **V1 (A, B):**  
  - **A > B (HIGH):** A increases by 1, B remains unchanged.  
  - **A = B (EQUAL):** B increases by 1.  
  - **B > A (LOW):** B decreases by 1.  

- **V2 (B, C):**  
  - **B > C (LOW):** B decreases by 1, C increases by 1.  
  - **B = C (EQUAL):** B decreases by 1.  
  - **C > B (HIGH):** C increases by 1.  

- **V3 (C, D):**  
  - **C = D (EQUAL):** D decreases by 1.  
  - **C > D (HIGH):** C decreases by 1.  
  - **D > C (LOW):** D decreases by 1.  

**Applicability:**  
These rules are derived from trajectories (e.g., H01, H02, H04) where valve openings directly alter tank levels based on comparisons. Resolved cases include consistent patterns (e.g., V3 reducing D when C=D). Unresolved cases (e.g., H03 step 1 for V1) may involve special scenarios or data inconsistencies.  

**Unresolved Cases:**  
- Trajectory H03 step 1 (V1, B > A) shows B increasing by 1, conflicting with the rule for B > A (B decreases).  
- Trajectory H06 step 1 (V1, B > A) shows B decreasing by 1, aligning with the rule.  

**Example:**  
If before opening V1, A=6, B=4 (A > B), then A becomes 7, B remains 4.  
If before opening V2, B=8, C=5 (B > C), then B becomes 7, C becomes 6.  
If before opening V3, C=6, D=6 (equal), then D becomes 5.  

**Notes:**  
- All changes occur simultaneously.  
- If a tank's level drops below zero, set it to zero.  
- This skill applies to all trajectories with consistent patterns, but exceptions may exist.