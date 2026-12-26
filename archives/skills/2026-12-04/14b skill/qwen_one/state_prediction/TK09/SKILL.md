

### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**

1. **Valve V1 (A-B):**
   - **HIGH (A > B):** B decreases by 1, C increases by 1, D increases by 1.
     - *Example:* H05, H08.
   - **LOW (A < B):** B decreases by 1, C decreases by 1, D increases by 1.
     - *Example:* H04.
   - **EQUAL (A = B):** C decreases by 1.
     - *Example:* H01, H07.

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1, D increases by 1.
     - *Example:* H03.
   - **LOW (B < C):** B decreases by 1, C decreases by 1, D increases by 1.
     - *Example:* H02.
   - **EQUAL (B = C):** A decreases by 1, C increases by 1.
     - *Example:* H01, H06.

3. **Valve V3 (C-D):**
   - **HIGH (C > D):** C increases by 1, D decreases by 1, B increases by 1.
     - *Example:* H09.
   - **LOW (C < D):** C decreases by 1, D increases by 1, B decreases by 1.
     - *Example:* H03.
   - **EQUAL (C = D):** A decreases by 1, B decreases by 1, C increases by 1.
     - *Example:* H02, H07.

**Unresolved Cases:**
- **V1 (LOW):** In some cases (e.g., H06, H09), opening V1 when A < B resulted in no change, conflicting with the observed pattern. This may indicate exceptions or additional conditions not captured by the current rules.
- **V2 (EQUAL):** In some instances (e.g., H07), opening V2 when B = C resulted in no change, contradicting the EQUAL rule.
- **V3 (EQUAL):** In H02, opening V3 when C = D caused A and B to decrease, but in other cases (e.g., H07), only A and B decreased. This inconsistency requires further validation.

**Applicability:**
- Rules are supported by successful trajectories (reward=1) where changes align with the described patterns. Failed trajectories (reward=0) may involve violations of these rules or insufficient budget to reach the goal. Always verify comparisons before applying changes.