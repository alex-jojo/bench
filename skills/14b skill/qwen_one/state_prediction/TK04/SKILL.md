

### Skill: Valve Operation Rules Based on Tank Comparisons

**Rules for Valve Actions:**

1. **Valve V1 (A-B):**
   - **LOW (A < B):** B increases by 1.
   - **HIGH (A > B):** A increases by 1.
   - **EQUAL (A = B):** A decreases by 1.

2. **Valve V2 (B-C):**
   - **LOW (B < C):** C increases by 1.
   - **HIGH (B > C):** B decreases by 1, C increases by 1.
   - **EQUAL (B = C):** B increases by 1.

3. **Valve V3 (C-D):**
   - **LOW (C < D):** D increases by 1.
   - **HIGH (C > D):** C decreases by 1, D increases by 1.
   - **EQUAL (C = D):** D increases by 1.

**Applicability and Exceptions:**
- These rules align with most trajectories (e.g., H01, H02, H05, H07), where the connected tanks' levels change as specified. However, **exceptions exist**:
  - **H04 Step 1:** V2 opened on equal B-C (6-6) led to both increasing by 1, contradicting the rule for EQUAL (B increases by 1).
  - **H03 Step 1:** V1 opened on HIGH A-B (7-6) increased A by 1 instead of transferring from A to B (as in H07's V2 steps).
  - **H02 Step 3:** V1 opened on EQUAL A-B (6-6) decreased A by 1, consistent with the rule, but other tanks (C) also changed, which is unexplained by the rules.

**Unresolved Cases:**
- **Non-connected tank changes:** Some trajectories (e.g., H02 Step 3, H03 Step 1) show changes in tanks not connected to the opened valve, violating the assumption that only connected tanks are affected. This may indicate additional hidden rules or contextual factors not captured by the current observations.

**Trajectory Evidence:**
- **H01:** V3 (C-D EQUAL) → D+1.
- **H02 Step 1:** V1 (A < B) → B+1.
- **H04 Step 1:** V2 (B=C) → B+1, C+1 (contradicts EQUAL rule).
- **H07 Step 1:** V2 (B > C) → B-1, C+1.
- **H05 Step 2:** V1 (A=B) → A-1.

**Conclusion:** The rules above provide a consistent framework for most cases but require further refinement to address exceptions and non-connected tank changes.