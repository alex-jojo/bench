---
name: state-prediction-tk08-h05
description: |
  **Skill: Valve Effects Based on Tank Comparisons (H05)**
---

# Valve Effects Based on Tank Comparisons (H05)

## Purpose
Apply specific level changes to tanks based on valve action and comparison state derived from valve-comparison-logic

## When to Use
When executing valve actions (V1, V2, or V3) after determining the comparison state for connected tanks

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening valve | provides: comparison state for connected tanks]
2. Apply valve-specific rules based on the comparison state:
   - **V1 (A-B):**
     - **HIGH (A > B):** B increases by 1, others unchanged. *(Observed in H05 step 2)*
     - **EQUAL (A = B):** A+1, B-1, C-1, D unchanged. *(Observed in H05 step 4)*
     - **LOW (A < B):** Untested.
   - **V2 (B-C):**
     - **HIGH (B > C):** A-1, B+1, C-1, D unchanged. *(Observed in H05 step 3)*
     - **LOW (B < C):** Untested.
     - **EQUAL (B = C):** Untested.
   - **V3 (C-D):**
     - **LOW (C < D):** A-1, C-1, D+1, B unchanged. *(Observed in H05 step 1)*
     - **HIGH (C > D):** Untested.
     - **EQUAL (C = D):** Untested.

## Verification
Confirm that:
- The comparison state is obtained via valve-comparison-logic
- Observed rules produce correct level changes for tested scenarios
- Untested cases remain marked as such

## Constraints / Guardrails
- Rules apply only to trajectory H05 data
- Untested comparison scenarios may produce unexpected results
- No changes are applied if the comparison state is unknown

## Output
Updated water levels [A, B, C, D] after applying valve action rules
