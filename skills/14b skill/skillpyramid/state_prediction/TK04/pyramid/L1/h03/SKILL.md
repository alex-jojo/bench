---
name: state-prediction-tk04-h03
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (H03 Specific Rules)
---

# Valve Action Effects Based on Tank Comparisons (H03 Specific Rules)

## Purpose
Apply valve action effects observed in trajectory H03 by reusing tank comparison logic and applying trajectory-specific change patterns.

## When to Use
When executing valve actions (V1, V2, or V3) where the effects are known from trajectory H03 observations.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison state (HIGH/LOW/EQUAL)]
2. For the resulting comparison state and valve:
   - **V1 (A-B):** Apply [+1, 0, -1, +1] when HIGH (A > B)
   - **V2 (B-C):** Apply [+1, -1, +1, 0] when HIGH (B > C)
   - **V3 (C-D):** Apply [+1, 0, +1, -1] when LOW (C < D)
3. Clamp any negative levels to 0 after applying changes

## Verification
Confirm that the reuse reference produces the expected trajectory H03 patterns for:
- V1 HIGH (A > B): [A+1, B, C-1, D+1]
- V2 HIGH (B > C): [A+1, B-1, C+1, D]
- V3 LOW (C < D): [A+1, B, C+1, D-1]

## Constraints / Guardrails
- Only applies to comparison states observed in trajectory H03
- Does not handle untested comparison cases (V1 EQUAL/LOW, V2 EQUAL/LOW, V3 HIGH/EQUAL)
- Relies on shared skill for comparison state determination
- Explicitly clamps negative levels to 0 as a local constraint

## Output
Modified water levels [A', B', C', D'] following H03-specific valve action patterns
