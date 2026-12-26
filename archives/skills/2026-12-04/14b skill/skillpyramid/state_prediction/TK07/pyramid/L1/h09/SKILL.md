---
name: state-prediction-tk07-h09
description: |
  Provisional Skill for Valve Actions with Reused Comparison Logic
---

# Provisional Skill for Valve Actions

## Purpose
Apply tank level changes based on valve actions, reusing comparison state evaluation for V1 (A-B), V2 (B-C), and V3 (C-D).

## When to Use
After determining the comparison state for a valve via [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state], apply the corresponding level changes to tanks A-D.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. **Call [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state] to determine the comparison state for the specified valve.**
2. **V1 (A-B comparison):**
   - If comparison state is HIGH (A > B): 
     - B decreases by 1, C increases by 1 (Trajectory H09 Step 3).
   - If comparison state is EQUAL or LOW (A ≤ B): 
     - No defined action in tested scenarios.
3. **V2 (B-C comparison):**
   - If comparison state is EQUAL (B = C): 
     - A decreases by 1, D increases by 1 (Trajectory H09 Steps 1-2).
   - If comparison state is LOW (B < C): 
     - A decreases by 1, B increases by 1, C decreases by 1 (Trajectory H09 Steps 5-8).
   - If comparison state is HIGH (B > C): 
     - No defined action in tested scenarios.
4. **V3 (C-D comparison):**
   - If comparison state is LOW (C < D): 
     - B decreases by 1 (Trajectory H09 Steps 4, 6-7).
   - If comparison state is EQUAL or HIGH (C ≥ D): 
     - No defined action in tested scenarios.
5. Clamp all tank levels to ≥ 0 after applying changes.

## Verification
- Confirm that the comparison state was evaluated before applying changes.
- Verify that tank levels are updated according to the rules for the observed state.
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only applies to valves V1, V2, or V3.
- Actions are only defined for tested comparison states (EQUAL, LOW); HIGH states are untested.
- Does not handle invalid valve inputs or missing comparison state data.

## Output
Updated water levels in tanks A, B, C, D after applying valve action changes.
