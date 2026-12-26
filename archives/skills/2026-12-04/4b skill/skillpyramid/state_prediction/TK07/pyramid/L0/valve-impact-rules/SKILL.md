---
name: valve-impact-rules
description: |
  **Valve Impact Rules**
---

A canonical skill defining valve effects based on tank comparisons (HIGH, EQUAL, LOW) with simultaneous tank level changes, clamped to zero if negative.

# Valve Impact Rules

## Purpose
Define valve behavior based on tank comparisons, applying simultaneous changes to assigned tanks and clamping negative values to zero.

## When to Use
When a valve is opened, determine its effect based on the comparison of its assigned tanks (HIGH, EQUAL, LOW) and apply the corresponding changes.

## Inputs / Expected Context
- Current tank levels [A, B, C, D] (nonnegative integers)
- Valve to open (V1, V2, or V3)
- Comparison result between assigned tanks (HIGH, EQUAL, LOW)

## Workflow
1. **Determine comparison**: Compare assigned tanks (e.g., V1: A/B, V2: B/C, V3: C/D).
2. **Apply valve effect**:
   - **V1 (A/B)**:
     - HIGH (A > B): B → -1, C → +1
     - EQUAL (A = B): A → +1, B → +1, D → -1
     - LOW (A < B): B → +1, C → -1
   - **V2 (B/C)**:
     - HIGH (B > C): C → -1
     - EQUAL (B = C): A → -1, D → +1
     - LOW (B < C): B → +1, C → -1
   - **V3 (C/D)**:
     - HIGH (C > D): C → +1
     - EQUAL (C = D): B → +1, C → +1, D → +1
     - LOW (C < D): B → -1
3. **Apply changes simultaneously**:
   - Clamp all tank levels to ≥0 after changes.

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
