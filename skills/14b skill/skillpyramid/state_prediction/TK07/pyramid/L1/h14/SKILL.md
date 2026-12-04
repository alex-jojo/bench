---
name: state-prediction-tk07-h14
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Apply specific tank level changes based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks for V2 (B-C) and V3 (C-D) when a valve is opened.

## When to Use
After determining the comparison state for V2 or V3 using [reuse skill: valve-comparison-state-evaluator | when: valve action | provides: comparison state], apply the corresponding tank level changes.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V2 or V3)

## Workflow
1. Use [reuse skill: valve-comparison-state-evaluator | when: valve action | provides: comparison state] to determine the comparison state for the specified valve (V2 or V3).
2. **V2 (B vs C):**
   - If comparison state is **LOW (B < C):** Apply `A-1, B+1, C-1, D 0`  
   - If comparison state is **EQUAL (B = C):** Apply `A-1, D+1`  
   - If comparison state is **HIGH (B > C):** [Unresolved case - no tested effect]  
3. **V3 (C vs D):**
   - If comparison state is **LOW (C < D):** Apply `B-1, others 0`  
   - If comparison state is **EQUAL (C = D):** [Unresolved case - no tested effect]  
   - If comparison state is **HIGH (C > D):** [Unresolved case - no tested effect]  
4. Apply all changes simultaneously across all four tanks. Clamp any negative values to zero.

## Verification
- Confirm that the comparison state is obtained via [reuse skill: valve-comparison-state-evaluator | when: valve action | provides: comparison state].
- Confirm that changes match the rules for the observed comparison state.
- Ensure negative tank levels are clamped to zero.

## Constraints / Guardrails
- Only supports V2 and V3 valves.
- Unresolved cases (HIGH, EQUAL for V2/V3) require further testing.
- Changes must be applied simultaneously to all tanks.

## Output
Updated water levels in tanks A, B, C, D after applying valve action effects.
