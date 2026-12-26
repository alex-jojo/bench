---
name: state-prediction-tk08-h11
description: |
  Skill: Valve Action Effects from Trajectory H11 (with comparison logic reuse)
---

# Valve Action Effects from Trajectory H11

## Purpose
Apply specific tank-level changes based on valve actions and comparison states, using delegated comparison logic

## When to Use
When executing valve actions (V1, V2, or V3) in the context of trajectory H11's observed patterns

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened
- [reuse skill: valve-comparison-logic | when: before valve action | provides: comparison state for connected tanks]

## Workflow
1. For the target valve, use valve-comparison-logic to determine the state of connected tanks:
   - V1: Compare A (LEFT) vs B (RIGHT)
   - V2: Compare B (LEFT) vs C (RIGHT)
   - V3: Compare C (LEFT) vs D (RIGHT)
2. Apply changes based on comparison state:
   **V1 (A-B):**
   - **HIGH (A > B):** B increases by 1 (e.g., [6,3,3,7] → [6,4,3,7])
   - **LOW (A < B):** B decreases by 1, D increases by 1 (e.g., [4,5,1,8] → [4,4,1,9])
   - **EQUAL (A = B):** No change (untested in H11)
   **V2 (B-C):**
   - **HIGH (B > C):** B increases by 1, C decreases by 1, A decreases by 1 (e.g., [5,4,2,8] → [4,5,1,8])
   - **LOW (B < C):** Untested in H11
   - **EQUAL (B = C):** No change (untested in H11)
   **V3 (C-D):**
   - **LOW (C < D):** C decreases by 1, D increases by 1, A decreases by 1 (e.g., [6,4,3,7] → [5,4,2,8])
   - **HIGH (C > D):** Untested in H11
   - **EQUAL (C = D):** No change (untested in H11)

## Verification
Confirm that:
- Valve-comparison-logic is called before applying changes
- Observed H11 patterns (e.g., V1 LOW → B-1/D+1) are preserved
- Untested cases (EQUAL states, unobserved valve behaviors) are explicitly noted

## Constraints / Guardrails
- Only applies to trajectory H11's observed patterns
- Does not handle unobserved valve behaviors (e.g., V2 LOW, V3 HIGH)
- Requires valve-comparison-logic to be available for state determination

## Output
Modified water levels [A, B, C, D] after applying valve action effects
