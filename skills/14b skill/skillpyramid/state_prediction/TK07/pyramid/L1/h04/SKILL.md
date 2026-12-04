---
name: state-prediction-tk07-h04
description: |
  Skill: Valve Effect Patterns from Trajectory H04 with Reused Comparison Logic
---

# Valve Effect Patterns from Trajectory H04

## Purpose
Apply predefined tank level changes based on valve action and comparison state (HIGH/EQUAL/LOW) between assigned tanks, using a reusable comparison evaluator.

## When to Use
When executing a valve action (V1, V2, or V3) and needing to determine the comparison state between assigned tanks.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. **Determine comparison state** using [reuse skill: valve-comparison-state-evaluator | when: valve action | provides: comparison state (HIGH/EQUAL/LOW)].
2. **Apply valve-specific rules** based on the comparison state:
   - **V1 (A-B comparison):**
     - **HIGH:** `[0, -1, +1, 0]` (A unchanged, B-1, C+1, D unchanged).
     - *Unresolved:* Effects for EQUAL (A=B) or LOW (A < B) not tested.
   - **V2 (B-C comparison):**
     - **LOW:** `[-1, +1, -1, 0]` (A-1, B+1, C-1, D unchanged).
     - **HIGH:** `[0, 0, -1, 0]` (C-1, others unchanged).
     - *Unresolved:* Effect for EQUAL (B=C) not tested.
   - **V3 (C-D comparison):**
     - **HIGH:** `[+1, -1, +1, 0]` (A+1, B-1, C+1, D unchanged).
     - *Unresolved:* Effects for EQUAL (C=D) or LOW (C < D) not tested.
3. **Apply changes simultaneously** to all four tanks, clamping negative values to zero.
4. **Verify** that all tested cases reach the goal state.

## Verification
- Confirm that the comparison state is evaluated using the reusable evaluator.
- Ensure that the correct tank level changes are applied based on the comparison state.
- Validate that negative values are clamped to zero.

## Constraints / Guardrails
- Only valid for valves V1, V2, or V3.
- Avoid assuming effects for untested comparison states (e.g., V1 EQUAL, V2 EQUAL, V3 LOW).
- Changes are applied simultaneously; partial updates are not allowed.

## Output
Updated water levels in tanks A, B, C, D after applying the valve action and corresponding level changes.
