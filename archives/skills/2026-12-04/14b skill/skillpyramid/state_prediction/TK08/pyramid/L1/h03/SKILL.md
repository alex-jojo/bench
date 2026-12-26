---
name: state-prediction-tk08-h03
description: |
  Skill: Valve Effect Rules from Trajectory H03 (with comparison logic reuse)
---

### Skill: Valve Effect Rules from Trajectory H03

**Observed Rules:**
- **V3 (C-D pair):**
  - **EQUAL (C=D):** Increases **A** by 1 (steps 1-3 of H03).
  - **LOW (C<D):** Decreases **A** and **C** by 1, increases **D** by 1 (steps 5 and 7 of H03).
- **V2 (B-C pair):**
  - **EQUAL (B=C):** Decreases **A** and **B** by 1 (step 6 of H03).
- **V1 (A-B pair):**
  - **LOW (A<B):** Decreases **B** by 1, increases **D** by 1 (step 4 of H03).

**Unresolved Cases:**
- **V1:** No data for **EQUAL (A=B)** or **HIGH (A>B)**.
- **V2:** No data for **HIGH (B>C)** or **LOW (B<C)**.
- **V3:** No data for **HIGH (C>D)**.

**Applicability:**
- The observed rules apply to the specific comparison cases in H03. Untested scenarios (e.g., V3 when C>D) remain unconfirmed. No generalizations beyond the observed cases are valid. 

**Trajectory Evidence:**
- H03 confirms the above rules via steps 1-7. Other possibilities (e.g., V1 in EQUAL/HIGH) are untested and cannot be ruled out.

## Workflow
1. [reuse skill: valve-comparison-logic | when: valve action is initiated | provides: comparison state (HIGH/LOW/EQUAL)]
2. Apply valve-specific rules based on the comparison state:
   - For **V3 (C-D pair):**
     - If EQUAL: Increase A by 1
     - If LOW: Decrease A and C by 1, increase D by 1
   - For **V2 (B-C pair):**
     - If EQUAL: Decrease A and B by 1
   - For **V1 (A-B pair):**
     - If LOW: Decrease B by 1, increase D by 1
3. Adjust tank levels according to the rules, ensuring no negative values.

## Verification
Confirm that:
- The comparison state is determined via [reuse skill: valve-comparison-logic]
- The correct rule is applied for the valve and comparison state
- No tank level falls below zero after adjustments
