---
name: state-prediction-tk07-h18
description: |
  **Skill: Valve Action Patterns from Trajectory H18** with reusable comparison state evaluation
---

# Valve Action Patterns from Trajectory H18

## Purpose
Apply predefined tank level changes based on valve action and comparison state (HIGH/EQUAL/LOW) between assigned tanks, delegating comparison evaluation to a shared atomic skill.

## When to Use
When executing a valve action (V1, V2, or V3) and the current tank levels match the observed comparison state from trajectory H18.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: evaluating valve action | provides: comparison state between assigned tanks]
2. Identify the valve's assigned tanks:
   - V1: A (left) vs B (right)
   - V2: B (left) vs C (right)
   - V3: C (left) vs D (right)
3. Apply changes based on the comparison state:
   - **V1 (A vs B)**:
     - **EQUAL**: `[+1, +1, 0, -1]` (e.g., step 1 of H18)
     - **HIGH**: `[0, -1, +1, 0]` (steps 4–5 of H18)
   - **V3 (C vs D)**:
     - **HIGH**: `[+1, -1, +1, 0]` (steps 2–3 of H18)
   - **V2 (B vs C)**:
     - **LOW**: `[-1, +1, -1, 0]` (step 6 of H18)
4. Clamp any negative tank levels to zero after applying changes.

## Verification
- Confirm the comparison state is evaluated using the reusable evaluator.
- Validate that the tank level changes match the rules for the observed state.
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only applies tested patterns from trajectory H18.
- Unresolved cases: V1 in LOW, V2 in EQUAL/HIGH, V3 in EQUAL/LOW require further validation.
- Does not handle unobserved comparison states or alternative change patterns.

## Output
Updated tank levels after applying valve action, with negative values clamped to zero.
