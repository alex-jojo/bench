---
name: state-prediction-tk04-h05
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (H05)
---

# Valve Action Effects Based on Tank Comparisons (H05)

## Purpose
Apply valve-specific water level changes based on observed patterns from trajectory H05, delegating tank comparison logic to a shared operation.

## When to Use
When executing valve actions (V1, V2, or V3) and the current tank levels match the observed conditions from trajectory H05.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison-based level changes]
2. For observed cases in trajectory H05:
   - V1 on EQUAL: Decrease A by 1
   - V3 on EQUAL: Increase D by 1
   - V2 on LOW: Increase D by 1

## Verification
Confirm that the shared comparison logic produces the same results as the explicitly defined patterns for the observed cases in trajectory H05.

## Constraints / Guardrails
- Only applies to the observed scenarios from trajectory H05
- Does not assume behavior for unobserved comparison states (e.g., V1 on HIGH, V2 on EQUAL)
- Negative levels are clamped to 0 via the shared operation

## Output
Modified water levels [A', B', C', D'] following the valve action and observed change patterns
