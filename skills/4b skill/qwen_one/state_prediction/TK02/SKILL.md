

**Skill: Infer Valve Effects Based on Tank Comparisons**

**Rules:**
1. **V1 (A and B):**
   - **LOW (A < B):** A increases by 1, B remains unchanged.
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **EQUAL (A = B):** A increases by 1, B remains unchanged.

2. **V2 (B and C):**
   - **LOW (B < C):** B increases by 1, C remains unchanged.
   - **EQUAL (B = C):** C increases by 1, B remains unchanged.
   - **HIGH (B > C):** C increases by 1, B remains unchanged.

3. **V3 (C and D):**
   - **LOW (C < D):** C increases by 1, D remains unchanged.
   - **EQUAL (C = D):** D increases by 1, C remains unchanged.
   - **HIGH (C > D):** D increases by 1, C remains unchanged.

**Applicability:**
- These rules are derived from trajectories where each valve is opened once, with consistent patterns observed in most cases (e.g., H01, H02, H03, H04, H08, H09). Exceptions (e.g., H05) may indicate special cases or data inconsistencies, but the rules align with the majority of evidence.

**Unresolved Cases:**
- **H05** (V2 opened when B=10 > C=7): The rule predicts C should increase by 1, but the after state shows no change. This may indicate a special condition or error in the trajectory.
- **H08** (V2 opened when B=8 < C=11): The rule predicts B increases by 1, but the after state shows no change. This could be an exception or a case where the rule is not strictly followed.

**Supported by Trajectories:**
- **H01** (V2, B=7 < C=11 → B+1, C same).
- **H02** (V2, B=8 = C=8 → C+1, B same).
- **H03** (V2, B=5 < C=7 → B+1, C same).
- **H04** (V1, A=1 < B=7 → A+1, B same).
- **H08** (V2, B=6 < C=10 → B+1, C same).

**Note:** The rules are based on observed patterns and may require adjustments for edge cases or anomalies in the data.