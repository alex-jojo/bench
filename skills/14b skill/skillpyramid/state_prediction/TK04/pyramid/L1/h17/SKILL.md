---
name: state-prediction-tk04-h17
description: |
  Skill: Valve Behavior from Trajectory H17 (Delegates to Shared Comparison Logic)
---

# Valve Behavior from Trajectory H17

## Purpose
Apply valve-specific water level changes based on observed patterns from trajectory H17, using a shared comparison-based mechanism.

## When to Use
When executing valve actions (V1, V2, or V3) where the effect depends on comparisons between connected tanks, as observed in H17.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action | provides: comparison state (HIGH/LOW/EQUAL)]
2. Based on the returned comparison state and H17-specific rules:
   - For V1 (A vs B):
     - If HIGH: A+1, C-1, D+1
     - If LOW: B+1, C-1, D+1
     - If EQUAL: No change
   - For V2 (B vs C):
     - If EQUAL: B+1, C+1
     - If HIGH: A+1, B-1, C+1
     - If LOW: B+1, C-1
   - For V3 (C vs D):
     - If HIGH: C-1, D+1
     - If LOW: C+1, D-1
     - If EQUAL: No change
3. Clamp all resulting levels to 0 if negative

## Verification
Confirm that the shared skill's implementation matches the observed patterns from H17:
- V1 (A > B): A+1, C-1, D+1
- V2 (B = C): B+1, C+1
- V2 (B > C): A+1, B-1, C+1

## Constraints / Guardrails
- Only the specified valve is active (others remain closed)
- Negative tank levels are clamped to 0
- Changes apply to all four tanks simultaneously
- Unobserved comparison scenarios follow the shared skill's default behavior (no assumptions made)

## Output
Modified water levels [A', B', C', D'] after applying valve effects based on tank comparisons and H17-specific patterns
