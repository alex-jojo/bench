

### Skill: Valve Action Rules Based on Tank Comparisons

**Rules for Valve Actions:**

1. **V1 (A and B):**
   - **HIGH (A > B):** Decrease A by 1, increase C by 1, decrease D by 1.
   - **EQUAL (A = B):** Decrease A by 1.
   - **LOW (A < B):** Decrease A by 1, increase C by 1.

2. **V2 (B and C):**
   - **HIGH (B > C):** Decrease B by 1, increase D by 1.
   - **EQUAL (B = C):** Increase C by 1.
   - **LOW (B < C):** Increase C by 1, increase D by 1.

3. **V3 (C and D):**
   - **HIGH (C > D):** Decrease C by 1, increase A by 1.
   - **EQUAL (C = D):** Increase C by 1.
   - **LOW (C < D):** Decrease C by 1, increase A by 1, increase B by 1.

**Applicability and Exceptions:**
- These rules are derived from consistent changes across multiple trajectories (e.g., H01, H02, H05, H08). However, some cases (e.g., H06's step 3) show minor inconsistencies in D's behavior, possibly due to overlapping valve interactions or edge cases where multiple tanks are adjusted simultaneously.
- **Unresolved Cases:** Trajectories like H06 and H02 demonstrate variations in D's adjustment when V3 is opened in LOW scenarios, suggesting potential dependencies on other tanks or unaccounted factors. Further data may refine these rules.

**Evidence:**
- **H01 (V3 EQUAL):** C increases by 1, D remains same.
- **H02 (V2 HIGH):** B decreases by 1, D increases by 1.
- **H05 (V1 LOW):** A decreases by 1, C increases by 1.
- **H08 (V1 HIGH):** A decreases by 1, C increases by 1, D decreases by 1.

**Conclusion:** Apply the above rules based on the comparison of the assigned tanks. If discrepancies arise, prioritize the most frequent patterns and flag unresolved cases for further analysis.