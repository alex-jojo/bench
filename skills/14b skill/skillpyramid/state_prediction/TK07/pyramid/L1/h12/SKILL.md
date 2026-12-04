---
name: state-prediction-tk07-h12
description: |
  Skill: Valve Behavior from Trajectory H12 with comparison state evaluation
---

# Valve Behavior from Trajectory H12

## Purpose
Apply tank level changes based on valve actions (V1, V2, V3) and the comparison state (HIGH/EQUAL/LOW) between assigned tanks, using a reusable comparison state evaluator.

## When to Use
When simulating the effect of opening a specific valve (V1, V2, or V3) on tank levels, based on the observed rules from trajectory H12.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: evaluating valve action | provides: comparison state (HIGH/EQUAL/LOW)]
2. Based on the valve and returned comparison state, apply the following changes:
   - **V1 (A-B comparison):**
     - **LOW (A < B):** Decrease B by 1.
     - **EQUAL (A = B):** Increase A and B by 1, decrease C and D by 1.
   - **V2 (B-C comparison):**
     - **EQUAL (B = C):** Decrease A by 1, increase D by 1.
     - **LOW (B < C):** Increase B by 1, decrease C by 1.
   - **V3 (C-D comparison):**
     - **LOW (C < D):** Decrease B by 1.
3. Clamp any resulting tank level below zero to zero.
4. Return the updated tank levels after applying all changes simultaneously.

## Verification
- Confirm the correct comparison state is evaluated using the reusable skill.
- Validate that changes align with the observed rules for tested cases (e.g., V2 EQUAL → A-1, D+1).
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only applies rules confirmed in trajectory H12; untested scenarios (e.g., V2 HIGH, V1 HIGH) may not have defined behavior.
- Changes are applied to all tanks simultaneously based on the valve and comparison state.

## Output
Updated water levels in tanks A, B, C, D after applying the valve action and clamping negative values to zero.
