---
name: state-prediction-tk04-h06
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Apply observed changes to tank levels when specific valves are opened, based on pre-action comparisons of connected tanks using a shared comparison operation.

## When to Use
When opening a valve (V1, V2, or V3) and needing to update tank levels according to trajectory-observed patterns for specific comparison states (HIGH/LOW).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve opened | provides: comparison state (HIGH/LOW/EQUAL) for connected tanks]
2. Use the comparison state to apply valve-specific level changes to all four tanks:
   - For V1 (A vs B): 
     - HIGH → A-1, B+1, C+0, D+0
     - LOW → A+1, B-1, C+0, D+0
     - EQUAL → No change
   - For V2 (B vs C): 
     - HIGH → A+0, B-1, C+1, D+0
     - LOW → A+0, B+1, C-1, D+0
     - EQUAL → No change
   - For V3 (C vs D): 
     - HIGH → A+0, B+0, C-1, D+1
     - LOW → A+0, B+0, C+1, D-1
     - EQUAL → No change
3. Clamp any negative values to 0

## Verification
Confirm that the shared skill's comparison state matches the actual tank levels for the specified valve (e.g., V2 returns HIGH when B > C). Verify that the applied changes match trajectory-observed patterns for the specific comparison state. Unobserved scenarios (EQUAL, untested conditions) must not be assumed.

## Constraints / Guardrails
- Only the specified valve is active (others remain closed)
- Negative tank levels are clamped to 0
- Changes apply to all four tanks simultaneously
- Do not assume change patterns for unobserved comparison states
- Valve-specific change rules must match trajectory-observed patterns

## Output
Modified water levels [A', B', C', D'] after applying the valve's effect based on the comparison state
