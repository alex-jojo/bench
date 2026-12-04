---
name: state-prediction-tk04-h14
description: |
  Valve Action Effects Based on Observed Trajectory H14
---

# Valve Action Effects from Trajectory H14

## Purpose
Apply specific water level changes when opening valves V1, V2, or V3 based on observed patterns from trajectory H14.

## When to Use
When executing valve actions (V1, V2, or V3) and the tank comparison state matches known patterns from trajectory H14.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
[reuse skill: tank-comparison-based-valve-effect | when: valve action and tank comparison | provides: determine comparison state (HIGH/LOW/EQUAL)]
1. Determine the comparison state (HIGH/LOW/EQUAL) for the valve's connected tanks using the shared tank comparison logic.
2. Apply the specific level changes observed in trajectory H14 for the identified valve and comparison state:
   - For V1: [A-1, B+1, C, D] if HIGH; [A+1, B-1, C, D] if LOW; [A, B, C, D] if EQUAL
   - For V2: [A, B-1, C+1, D] if HIGH; [A, B+1, C-1, D] if LOW; [A, B, C, D] if EQUAL
   - For V3: [A, B, C-1, D+1] if HIGH; [A, B, C+1, D-1] if LOW; [A, B, C, D] if EQUAL
3. Clamp any negative tank levels to 0.

## Verification
Confirm that the resulting water levels match the observed outcomes from trajectory H14 for the specific valve and comparison state.

## Constraints / Guardrails
- Only the specified valve is active during execution
- Negative tank levels are clamped to 0
- Only applies patterns explicitly observed in trajectory H14

## Output
Modified water levels [A', B', C', D'] after applying the valve action based on trajectory H14's observed patterns
