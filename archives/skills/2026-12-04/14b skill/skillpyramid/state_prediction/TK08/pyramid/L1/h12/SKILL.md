---
name: state-prediction-tk08-h12
description: |
  Provisional Skill for Valve Actions with Reused Comparison Logic
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B comparison):**
  - **LOW (A < B):** Applies `[0, -1, 0, +1]` change to tanks A-D.
  - **EQUAL (A = B):** Applies `[+1, -1, -1, 0]` change to tanks A-D.
- **V3 (C-D comparison):**
  - **HIGH (C > D):** Applies `[-1, 0, 0, -1]` change to tanks A-D.
  - **EQUAL (C = D):** Applies `[+1, 0, 0, 0]` change to tanks A-D.

**Applicability:**
- These rules are derived from **trajectory H12**, where V1 and V3 were used in specific comparison states (LOW, EQUAL for V1; HIGH, EQUAL for V3). The changes align with the observed before/after levels in each step.

**Unresolved Cases:**
- **Untested possibilities:** 
  - V1's **HIGH (A > B)** case (no evidence in H12).
  - V3's **LOW (C < D)** case (no evidence in H12).
  - All cases for **V2** (not used in H12).
- **Ruled out:** None, as the evidence does not contradict any untested scenario.

## Workflow
1. [reuse skill: valve-comparison-logic | when: valve action preparation | provides: tank comparison state]
2. Apply the following changes based on the comparison state and valve:
   - **V1 (A-B comparison):**
     - **LOW:** `[0, -1, 0, +1]`
     - **EQUAL:** `[+1, -1, -1, 0]`
   - **V3 (C-D comparison):**
     - **HIGH:** `[-1, 0, 0, -1]`
     - **EQUAL:** `[+1, 0, 0, 0]`
3. Apply changes to all tanks, clamping negative values to 0.

## Verification
Confirm that:
- The comparison state is determined using `valve-comparison-logic` before applying changes.
- The correct delta is applied for each valve-comparison pair.
- Negative tank levels are clamped to 0.

## Constraints / Guardrails
- Only applies to the specific tank pairs assigned to each valve
- Does not modify tank levels directly; uses `valve-comparison-logic` for state determination
- Must be used before any valve action is executed
