---
name: state-prediction-tk07-h20
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons with Reuse
---

## Skill: Valve Effect Rules Based on Tank Comparisons with Reuse

### Supported Rules
- **V1 (A and B):**
  - **HIGH (A > B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 is HIGH | provides: adjust levels based on comparison]
  - **LOW (A < B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 is LOW | provides: adjust levels based on comparison]
  - **EQUAL (A = B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 is EQUAL | provides: adjust levels based on comparison]

- **V2 (B and C):**
  - **EQUAL (B = C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 is EQUAL | provides: adjust levels based on comparison]
  - **LOW (B < C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 is LOW | provides: adjust levels based on comparison]
  - **HIGH (B > C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 is HIGH | provides: adjust levels based on comparison]

- **V3 (C and D):**
  - **LOW (C < D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 is LOW | provides: adjust levels based on comparison]
  - **EQUAL (C = D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 is EQUAL | provides: adjust levels based on comparison]
  - **HIGH (C > D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 is HIGH | provides: adjust levels based on comparison]

### Applicability
- Rules are derived from observed transitions in trajectory H20. Each valve's effect is determined solely by the comparison between its connected tanks.
- Changes to non-connected tanks (e.g., V2 affecting A and D) are explicitly defined in the rules.

### Unresolved Cases
- **V1's LOW and EQUAL comparisons:** No data exists to infer rules for these cases.
- **V2's HIGH comparison:** No data exists to infer rules for this case.
- **V3's EQUAL and HIGH comparisons:** No data exists to infer rules for these cases.

### Observations
- The trajectory confirms that opening a valve alters all four tanks simultaneously, with changes dependent on the comparison of its connected tanks.
- The rules for observed cases (e.g., V2's EQUAL and LOW) align with the given transitions, but other cases remain untested.
