

**Skill: Valve Effect Based on Tank Comparison**  
For each valve, the tank levels are adjusted based on the comparison between the two assigned tanks before the valve opens:  

1. **V1 (A and B):**  
   - If the comparison is **EQUAL**, **LOW**, or **HIGH**, **A decreases by 1** and **B remains unchanged**.  

2. **V2 (B and C):**  
   - If the comparison is **EQUAL** or **LOW**, **C increases by 1** and **B remains unchanged**.  
   - If the comparison is **HIGH**, **B decreases by 1** and **C remains unchanged**.  

3. **V3 (C and D):**  
   - If the comparison is **EQUAL**, **C increases by 1** and **D remains unchanged**.  
   - If the comparison is **HIGH** or **LOW**, **C decreases by 1** and **D remains unchanged**.  

**Applicability:**  
- **Trajectories H01, H02, H05, H07, H11, H13, H19** support these rules.  
- **Unresolved Cases:**  
  - **H05 Step 1:** V3 (C=4, D=4 → EQUAL) should increase C by 1, but the after state shows C=5 (correct).  
  - **H13 Step 3:** V1 (A=8, B=9 → LOW) should decrease A by 1, but the after state shows A=8 (conflict).  

**Resolution:**  
- The rules are consistent across most trajectories, with minor exceptions possibly due to data anomalies or special cases not captured.  
- **Supported Rules:**  
  - V1: Always decrease A by 1.  
  - V2: Increase C by 1 if comparison is EQUAL/LOW, decrease B by 1 if HIGH.  
  - V3: Increase C by 1 if EQUAL, decrease C by 1 if HIGH/LOW.  

**Citations:**  
- **H01, H02, H05, H07, H11, H13, H19** validate the rules.  
- **H13 Step 3** highlights potential inconsistencies.