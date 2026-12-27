

**Skill: Valve Delta Rules for Tank Levels**

**Rules for Valves and Comparison Cases:**

1. **V1 (A and B):**  
   - **HIGH (A > B):** Delta = `[+1, 0, 0, 0]`  
     *Applies when A > B (e.g., H04, H05, H07, H08).*  
   - **EQUAL (A = B):** Delta = `[+1, -1, -1, 0]`  
     *Applies when A = B (e.g., H12).*  
   - **LOW (A < B):** Delta = `[0, +1, 0, -1]`  
     *Applies when A < B (e.g., H17, H19).*  

2. **V2 (B and C):**  
   - **EQUAL (B = C):** Delta = `[-1, 0, -1, 0]`  
     *Applies when B = C (e.g., H01, H07, H11).*  
   - **HIGH (B > C):** Delta = `[-1, 0, -1, 0]`  
     *Applies when B > C (e.g., H01, H10, H11, H20).*  
   - **LOW (B < C):** Delta = `[-1, -1, +1, 0]`  
     *Applies when B < C (e.g., H03, H06, H13).*  

3. **V3 (C and D):**  
   - **HIGH (C > D):** Delta = `[0, 0, -1, 0]`  
     *Applies when C > D (e.g., H02, H14).*  
   - **EQUAL (C = D):** Delta = `[-1, 0, -1, 0]`  
     *Applies when C = D (e.g., H01, H03).*  
   - **LOW (C < D):** Delta = `[0, 0, 0, 0]`  
     *Applies when C < D (e.g., H14, H19).*  

**Unresolved Cases:**  
- **V1 in EQUAL case (H12):** Delta for C is `-1`, which contradicts the assumption of no effect on non-assigned tanks. This may require further validation.  
- **V2 in HIGH case (H14):** Delta for D is `+1`, inconsistent with other HIGH cases. This could indicate a special rule or data anomaly.  
- **V3 in LOW case (H14):** Delta is `[0, 0, 0, 0]`, but other LOW cases (e.g., H19) show no change, suggesting possible exceptions.  

**Trajectory Evidence:**  
- **H01:** V2 in EQUAL → `[-1, 0, -1, 0]`.  
- **H02:** V3 in HIGH → `[0, 0, -1, 0]`.  
- **H03:** V2 in LOW → `[-1, -1, +1, 0]`.  
- **H12:** V1 in EQUAL → `[+1, -1, -1, 0]`.  
- **H14:** V2 in HIGH → `[0, 0, 0, +1]` (conflict with other HIGH cases).  

**Conclusion:**  
The rules are derived from observed patterns in trajectories, but inconsistencies in certain cases (e.g., H14) suggest potential exceptions or incomplete data. Use the rules for most cases, but verify with additional evidence for unresolved scenarios.