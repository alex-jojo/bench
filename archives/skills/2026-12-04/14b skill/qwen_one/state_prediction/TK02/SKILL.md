

### Skill: Valve Operation Rules for Water Level Adjustments

**Rules for Valve Actions Based on Tank Comparisons:**

1. **V1 (A ↔ B):**
   - **HIGH (A > B):**  
     A decreases by 1, B remains same, C decreases by 1, D increases by 1.  
     *Example:* H01, H18.
   - **EQUAL (A = B):**  
     A increases by 1, B remains same, C remains same, D decreases by 1.  
     *Example:* H07, H14.
   - **LOW (A < B):**  
     A increases by 1, B remains same, C remains same, D remains same.  
     *Example:* H02, H03.

2. **V2 (B ↔ C):**
   - **HIGH (B > C):**  
     A decreases by 1, B remains same, C remains same, D remains same.  
     *Example:* H05.
   - **EQUAL (B = C):**  
     A remains same, B remains same, C increases by 1, D decreases by 1.  
     *Example:* H02, H03.
   - **LOW (B < C):**  
     A decreases by 1, B increases by 1, C remains same, D increases by 1.  
     *Example:* H01, H08.

3. **V3 (C ↔ D):**
   - **HIGH (C > D):**  
     C increases by 1, A, B, D remain same.  
     *Example:* H01, H06.
   - **EQUAL (C = D):**  
     A decreases by 1, B decreases by 1, C increases by 1, D remains same.  
     *Example:* H11 (special case).
   - **LOW (C < D):**  
     C decreases by 1, A, B, D remain same.  
     *Example:* H07, H16.

**Unresolved Cases:**  
- **V3 EQUAL:** The pattern (A-1, B-1, C+1, D 0) only appears in H11. No other trajectories confirm this rule, suggesting it may be a rare or context-specific exception.  
- **V2 HIGH:** Only H05 demonstrates this rule; further validation is needed to confirm consistency.

**Application:**  
Use these rules to predict tank level changes when a valve is opened, based on the comparison of its assigned tanks. Apply the corresponding adjustments to all four tanks simultaneously, ensuring levels do not drop below zero.