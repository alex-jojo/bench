---
name: state-prediction-tk07-h15
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Atomic Logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Rules for Valve Effects:**

- **V1 (A and B):**
  - **LOW (A < B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 LOW | provides: A+B adjustment]
  - **HIGH (A > B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 HIGH | provides: A+B adjustment]
  - **EQUAL:** [reuse skill: valve-adjustment-based-on-comparison | when: V1 EQUAL | provides: A+B adjustment]

- **V2 (B and C):**
  - **LOW (B < C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 LOW | provides: B+C adjustment]
  - **HIGH (B > C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 HIGH | provides: B+C adjustment]
  - **EQUAL:** [reuse skill: valve-adjustment-based-on-comparison | when: V2 EQUAL | provides: B+C adjustment]

- **V3 (C and D):**
  - **LOW (C < D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 LOW | provides: C+D adjustment]
  - **HIGH (C > D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 HIGH | provides: C+D adjustment]
  - **EQUAL:** [reuse skill: valve-adjustment-based-on-comparison | when: V3 EQUAL | provides: C+D adjustment]

**Observations from Trajectory H15:**
- **V1:** Consistently reduces the higher tank (B) by 1 when A < B (steps 1–2, 7).
- **V2:** Balances B and C by adjusting them oppositely when B < C (step 3) or B > C (step 6).
- **V3:** Increases C by 1 when C > D (step 4, 8), but D remains unchanged. No data for C < D.

**Unresolved Cases:**
- **V3 EQUAL:** No example in the trajectory to confirm behavior.
- **V1 HIGH:** No example where A > B to validate A's decrease.

**Evidence Rules Out:**
- **V1/HIGH:** A decrease in A when A > B (no data, but inferred from symmetry).
- **V2 EQUAL:** No change (confirmed by step 6).
- **V3 LOW:** No example to confirm C increases and D decreases.

**Applicability:**
- Rules apply to the specified valve and its connected tanks. Changes are applied simultaneously across all four tanks, with levels clamped to zero if negative.
