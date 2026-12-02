

```markdown
# Valve Action Skill for Water Level Adjustment (Instance TK03)

## Application Procedure

1. **Identify Valve and Tanks**: Determine the valve to open (V1, V2, or V3) and the tanks it affects:
   - **V1**: A-B comparison
   - **V2**: B-C comparison
   - **V3**: C-D comparison

2. **Compare Assigned Tanks**: Before opening the valve, compare the left tank (A/B/C) to the right tank (B/C/D) using the following states:
   - **HIGH**: Left > Right
   - **EQUAL**: Left == Right
   - **LOW**: Left < Right

3. **Apply Changes Based on Comparison**:
   - Use the rules below to determine the level changes for all four tanks (A, B, C, D).
   - If a level would drop below zero, set it to zero.

4. **Execute Simultaneously**: All changes from the valve action occur at once.

---

## Conditional Rules

### Valve V1 (A-B Comparison)

- **HIGH (A > B)**:
  - **A increases by +1**, **B remains unchanged**.
  - *Evidence*: H02, H03, H04, H05, H06, H07, H08, H12, H13, H15, H18, H19, H20.

- **EQUAL (A = B)**:
  - **A increases by +1**, **B decreases by -1**.
  - *Evidence*: H09, H12, H13, H19.
  - *Note*: Untested in most sources; derived from H09, H12, H13.

- **LOW (A < B)**:
  - **B increases by +1**, **D decreases by -1** (if D ≥ 1).
  - *Evidence*: H01, H04, H17, H19, H20.
  - *Note*: D is clamped to 0 if D would drop below zero.

---

### Valve V2 (B-C Comparison)

- **HIGH (B > C)**:
  - **D increases by +1**.
  - *Evidence*: H01, H02, H04, H08, H10, H11, H12, H14, H16, H17, H18, H19.
  - *Exception*: H07 observed a contradiction (D increased during V2, but V2 only affects B-C). This may indicate an error or unobserved rule.

- **EQUAL (B = C)**:
  - **A decreases by -1**, **C decreases by -1**.
  - *Evidence*: H01, H06, H10, H11, H12, H16, H19.
  - *Note*: If A or C would drop below zero, set to 0.

- **LOW (B < C)**:
  - **B decreases by -1**, **C increases by +1**.
  - *Evidence*: H01, H02, H03, H04, H05, H06, H07, H11, H12, H13, H15, H16, H19.

---

### Valve V3 (C-D Comparison)

- **HIGH (C > D)**:
  - **C decreases by -1**, **D remains unchanged**.
  - *Evidence*: H02, H03, H06, H07, H12, H13, H15, H16, H18, H19.

- **EQUAL (C = D)**:
  - **C decreases by -1**, **D remains unchanged**.
  - *Evidence*: H01, H06, H08, H10, H12, H13, H14, H16, H19, H20.
  - *Note*: If C would drop below zero, set to 0.

- **LOW (C < D)**:
  - **A decreases by -1**, **B increases by +1**, **C increases by +1**, **D remains unchanged**.
  - *Evidence*: H01, H04, H08, H09, H11, H12, H13, H14, H19, H20.
  - *Note*: A is clamped to 0 if A would drop below zero.

---

## Unresolved Cases

1. **V1 (A-B)**:
   - **EQUAL (A = B)**: Confirmed in H09, H12, H13, H19, but not universally tested.
   - **LOW (A < B)**: Confirmed in H01, H04, H17, H19, H20, but may vary in edge cases (e.g., D = 0).

2. **V2 (B-C)**:
   - **EQUAL (B = C)**: Confirmed in H01, H06, H10, H11, H12, H16, H19, but H07 observed a contradiction (D increased during V2).
   - **HIGH (B > C)**: Confirmed in H01, H02, H04, H08, H10, H11, H12, H14, H16, H17, H18, H19, but H07 may have an unobserved alternative.

3. **V3 (C-D)**:
   - **EQUAL (C = D)**: Confirmed in H01, H06, H08, H10, H12, H13, H14, H16, H19, H20, but behavior when C = D and D = 0 is untested.
   - **HIGH (C > D)**: Confirmed in H02, H03, H06, H07, H12, H13, H15, H16, H18, H19, but no evidence for D changes.

---

## Notes

- **Clamping Rule**: Any tank level below zero is set to zero.
- **Conflict Resolution**: Where multiple sources disagree (e.g., H07's V2 HIGH case), prioritize the most frequently observed behavior.
- **Unconfirmed Scenarios**: Rules for untested comparison states (e.g., V1 EQUAL, V2 HIGH) are based on limited evidence and require further validation.
```