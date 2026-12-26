---
name: state-prediction-tk04-h12
description: |
  Skill: Valve Effect Rules from Trajectory H12 with Shared Comparison Logic
---

# Valve Effect Rules from Trajectory H12

## Purpose
Apply H12-specific water level changes based on valve-connected tank comparisons using a shared comparison mechanism.

## When to Use
When executing V1 or V3 valve actions with the specific change patterns observed in H12 trajectory.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1 or V3)

## Workflow
1. Identify the valve's connected tank pair:
   - V1: A vs B
   - V3: C vs D
2. [reuse skill: tank-comparison-based-valve-effect | when: valve opened | provides: comparison state (HIGH/LOW/EQUAL)]
3. Apply H12-specific changes based on the comparison state:
   - For V1 (A-B):
     - EQUAL: A-1, B0, C+1, D0
     - LOW: B+1, others 0
   - For V3 (C-D):
     - HIGH: B-1, D+1, others 0
     - EQUAL: D+1, others 0
4. Clamp any resulting negative levels to 0

## Verification
Confirm that the change pattern matches the observed behavior for the specific valve and comparison state (HIGH/LOW/EQUAL) in H12 trajectory.

## Constraints / Guardrails
- Only V1 and V3 are supported (V2 is untested)
- Negative tank levels are clamped to 0
- Changes apply to all four tanks simultaneously
- Do not assume change patterns for unobserved comparison states

## Output
Modified water levels [A', B', C', D'] after applying H12-specific valve effects based on comparison state
