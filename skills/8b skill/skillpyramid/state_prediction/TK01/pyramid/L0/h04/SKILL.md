---
name: state-prediction-tk01-h04
description: |
  Skill: Valve Delta Rules for Tank Level Changes
---

### Skill: Valve Delta Rules for Tank Level Changes

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** [A+1, B, C, D] → Delta: `[1, 0, 0, 0]`  
    *Example:* Step 1: [8,5,9,10] → [9,5,10,10] (A increases by 1).
  - **EQUAL (A = B):** Not observed in the trajectory.
  - **LOW (A < B):** Not observed in the trajectory.

- **V2 (B-C):**
  - **LOW (B < C):** [B-1, C, D, A] → Delta: `[0, -1, 0, 0]`  
    *Example:* Step 4: [8,5,10,11] → [8,4,10,11] (B decreases by 1).
  - **EQUAL (B = C):** Not observed in the trajectory.
  - **HIGH (B > C):** Not observed in the trajectory.

- **V3 (C-D):**
  - **EQUAL (C = D):** [C, D+1, A, B] → Delta: `[0, 0, 0, 1]`  
    *Example:* Step 2: [9,5,10,10] → [9,5,10,11] (D increases by 1).
  - **LOW (C < D):** [C-1, D+1, A, B] → Delta: `[0, 0, -1, 1]`  
    *Example:* Step 3: [9,5,10,11] → [9,5,9,12] (C decreases by 1, D increases by 1).  
    *Note:* Step 3's observed change includes an unexplained decrease in A (from 9 → 8), which conflicts with the rule. This suggests a potential error in the trajectory or an untested scenario where non-connected tanks might be affected.
  - **HIGH (C > D):** Not observed in the trajectory.

**Unresolved Cases:**
- **V1 EQUAL/LOW:** No evidence in the trajectory.
- **V2 EQUAL/HIGH:** No evidence in the trajectory.
- **V3 HIGH:** No evidence in the trajectory.
- **Step 5 inconsistency:** When V1 is opened in a HIGH state (A=8, B=4), the observed change includes an unexplained increase in C (from 10 → 11), which violates the rule that V1 only affects A and B. This could indicate an error in the trajectory or an untested rule where other tanks might be indirectly affected.

**Observations:**
- The rules derived from the trajectory are consistent for V1-HIGH, V2-LOW, V3-EQUAL, and V3-LOW (except for the unexplained A change in Step 3).
- The trajectory's reward of 0 suggests the budget was exhausted, but the steps show valid rule applications. However, the inconsistency in Step 5 indicates that the rules may not cover all scenarios, or the example contains errors.
