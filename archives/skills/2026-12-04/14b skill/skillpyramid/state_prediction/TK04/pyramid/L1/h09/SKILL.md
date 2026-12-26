---
name: state-prediction-tk04-h09
description: |
  Skill: Valve Behavior Based on Tank Comparisons (Delegated to Shared Logic)
---

# Valve Behavior Based on Tank Comparisons (Delegated)

## Purpose
Determine valve effects by delegating tank comparisons to the shared `tank-comparison-based-valve-effect` skill and applying trajectory-specific level adjustments.

## When to Use
When applying valve actions (V1, V2, or V3) and needing to modify tank levels based on connected tank comparisons for trajectory H09.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison state (HIGH/LOW/EQUAL)]
2. Apply trajectory-specific level adjustments based on the returned comparison state:
   - For V1: If HIGH (A > B), decrement A and increment B; if LOW (A < B), increment A and decrement B; if EQUAL, no change.
   - For V2: If HIGH (B > C), decrement B and increment C; if LOW (B < C), increment B and decrement C; if EQUAL, no change.
   - For V3: If HIGH (C > D), decrement C and increment D; if LOW (C < D), increment C and decrement D; if EQUAL, no change.
3. Clamp any negative tank levels to 0.

## Verification
Confirm that the final levels match observed patterns for resolved cases in trajectory H09:
- V1: A < B → A+1, B-1; A > B → A-1, B+1; A = B → no change
- V2: B > C → B-1, C+1; B < C → B+1, C-1; B = C → no change
- V3: C > D → C-1, D+1; C < D → C+1, D-1; C = D → no change

## Constraints / Guardrails
- Only the specified valve is active (others remain closed)
- Negative tank levels are clamped to 0
- Unresolved cases follow the shared skill's general rules (no assumptions made about unobserved patterns)
- Trajectory-specific adjustment rules must be explicitly applied after comparison

## Output
Modified water levels [A', B', C', D'] after applying the valve's effect via the shared comparison logic and trajectory-specific adjustments
