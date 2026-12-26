---
name: state-prediction-tk11-h13
description: |
  Apply V3-specific delta rules with reuse of shared delta application logic
---

# V3 Action Rules with Shared Delta Application

## Purpose
Apply predefined delta vectors for V3 valve actions (C-D comparison) using shared delta application logic, with special handling for untested cases

## When to Use
When V3 is the active valve and C-D comparison case (HIGH, EQUAL, or LOW) is known from trajectory H13 observations

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Confirmed V3 valve action
- Observed C-D comparison case (HIGH, EQUAL, or LOW)

## Workflow
1. Confirm V3 is the active valve (applies to C-D comparison)
2. Compare C and D to determine case (HIGH, EQUAL, or LOW)
3. Select delta vector based on case:
   - HIGH: [0, -1, -1, 0]
   - EQUAL: [0, -1, +1, -1]
   - LOW: [0, 0, 0, 0] (untested, default to no change)
4. [reuse skill: valve-comparison-delta-application | when: V3 action | provides: delta application with clamping]
   - Pass selected delta vector and current water levels to the shared skill

## Verification
- Confirm delta vector matches H13 trajectory rules
- Validate C-D comparison case matches observed state
- Ensure shared skill correctly applies delta vector and clamps negative values
- Note that LOW case remains untested per trajectory H13

## Constraints / Guardrails
- LOW case for V3 remains untested and may produce unexpected results
- Requires explicit C-D comparison case input
- Does not handle conflicting or unobserved cases
- Relies on shared skill's clamping behavior for negative values

## Output
Updated water levels [A', B', C', D'] after applying V3-specific delta rules through shared delta application logic
