---
name: state-prediction-tk07-h19
description: |
  Provisional Skill for Valve Actions in Trajectory H19
---

# Provisional Skill for Valve Actions in Trajectory H19

## Purpose
Apply valve-specific tank level changes based on observed rules for trajectory H19, delegating comparison state evaluation to a shared evaluator.

## When to Use
When simulating the effects of a single valve action (V1/V2/V3) on tank levels for trajectory H19, given initial water levels and a specified valve.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. For the specified valve (V1/V2/V3), [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state between assigned tanks]
2. Based on the returned comparison state (HIGH/EQUAL/LOW), apply the corresponding tank level changes:  
   - For V2 (B-C):  
     - If state is **LOW**, apply: A-1, B+1, C-1, D-0  
   - For V3 (C-D):  
     - If state is **HIGH**, apply: A+1, B-1 (clamped to 0 if negative), C+1, D-0  
   - For V1 (A-B):  
     - If state is **HIGH**, apply: A-0, B-1 (clamped to 0 if negative), C+1, D-0  

## Verification
- Confirm comparison state matches expected result for the valve and current levels
- Validate tank level changes against confirmed examples from H19 (e.g., [4,2,10,6] → [3,3,9,6] for V2-LOW)

## Constraints / Guardrails
- Only applies to valves V1, V2, or V3
- Does not handle untested comparison states (EQUAL or reverse comparisons)
- Clamps negative levels to 0 after applying changes

## Output
Final water levels in tanks A, B, C, D after applying the valve action's changes
