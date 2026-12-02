---
name: valve-impact-rule-inference
description: |
  Abstract skill for inferring valve effects from tank comparison trajectories
---

# Valve Impact Rule Inference

## Purpose
Provide a framework for determining valve behavior based on tank comparison trajectories, applying deterministic effects and clamping negative values.

## When to Use
When analyzing valve effects from tank comparison data, particularly when observing patterns in tank level changes based on relative comparisons.

## Inputs / Expected Context
- Current tank levels [A, B, C, D] (nonnegative integers)
- Valve to analyze (V1, V2, or V3)
- Comparison result between assigned tanks (HIGH, EQUAL, LOW)

## Workflow
1. **Compare assigned tanks**: Determine the relationship (HIGH, EQUAL, LOW) between the tanks affected by the valve.
2. **Apply valve effect**: Execute the corresponding tank level changes based on the comparison result:
   - V1 (A/B): 
     - HIGH: B → -1, C → +1
     - EQUAL: A → +1, B → +1, D → -1
     - LOW: B → +1, C → -1
   - V2 (B/C): 
     - HIGH: C → -1
     - EQUAL: A → -1, D → +1
     - LOW: B → +1, C → -1
   - V3 (C/D): 
     - HIGH: C → +1
     - EQUAL: B → +1, C → +1, D → +1
     - LOW: B → -1
3. **Clamp values**: Ensure all tank levels remain nonnegative after applying changes.

## Verification
- Check that tank levels are nonnegative after applying changes.
- Validate that valve effects match observed trajectories (e.g., V1 HIGH → B-1, C+1).

## Constraints / Guardrails
- Only the specified valve's assigned tanks are modified.
- Changes are applied simultaneously, not sequentially.
- Negative tank levels are clamped to zero.
- Unobserved comparison cases (e.g., V3 EQUAL) are not defined.

## Output
Modified tank levels [A, B, C, D] after applying the valve's effect based on the comparison.
