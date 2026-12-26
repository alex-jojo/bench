---
name: state-prediction-tk02-h05
description: |
  Skill: Valve Action Effects from Trajectory H05 with Delta Reuse
---

# Valve Action Effects from Trajectory H05

## Purpose
Apply trajectory-specific delta rules for valve actions in H05 by selecting predefined vectors and reusing shared delta application logic.

## When to Use
When executing valve actions from trajectory H05 (V2 HIGH, V3 EQUAL/HIGH) with known delta rules, while acknowledging untested cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V2 or V3)
- Predefined delta rules for:
  - V2 HIGH (B > C): [-1, 0, 0, 0]
  - V3 EQUAL (C = D): [-1, -1, +1, 0]
  - V3 HIGH (C > D): [0, 0, +1, 0]

## Workflow
1. Identify the specified valve (V2 or V3)
2. Compare connected tanks:
   - V2: B vs C
   - V3: C vs D
3. Determine comparison case (HIGH/EQUAL)
4. Select the predefined delta vector for the valve and case:
   - V2 HIGH: [-1, 0, 0, 0]
   - V3 EQUAL: [-1, -1, +1, 0]
   - V3 HIGH: [0, 0, +1, 0]
5. [reuse skill: valve-delta-application | when: valve+delta vector | provides: delta application] with current levels and selected delta vector
6. Return updated levels with trajectory-specific delta rules

## Verification
- Confirm valve matches trajectory H05 constraints
- Validate comparison case aligns with supported rules
- Ensure correct delta vector is selected for tested cases
- Verify reuse call parameters match expected inputs

## Constraints / Guardrails
- Only supports V2 HIGH and V3 EQUAL/HIGH (untested cases remain undefined)
- Delta rules are fixed per trajectory observation
- Negative clamping is handled by shared skill

## Output
Water levels after applying trajectory H05's tested valve deltas, with untested cases left undefined
