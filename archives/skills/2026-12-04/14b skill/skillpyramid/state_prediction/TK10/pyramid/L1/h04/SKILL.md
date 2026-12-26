---
name: state-prediction-tk10-h04
description: |
  Skill: Valve Action Rules from Trajectory H04 with reusable comparison logic
---

# Valve Action Rules from Trajectory H04

## Purpose
Apply trajectory-specific valve action rules for tank level adjustments, leveraging a shared comparison mechanism for consistency.

## When to Use
When executing valve actions from Trajectory H04, where specific tank level adjustments depend on valve assignment and comparison states.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action triggered | provides: tank level adjustments based on comparison state]
2. Apply trajectory-specific overrides where defined:
   - For V1 (A-B):
     - If comparison is LOW (A < B): Set [A: 0, B: -1, C: 0, D: +1]
     - If comparison is HIGH (A > B): Set [A: +1, B: 0, C: -1, D: +1]
   - For V2 (B-C):
     - If comparison is HIGH (B > C): Set [A: +1, B: -1, C: 0, D: -1]
   - For V3 (C-D):
     - If comparison is EQUAL (C = D): Set [A: +1, B: +1, C: 0, D: -1]
3. Clamp any negative tank levels to 0

## Verification
- Confirm that the shared comparison adjustment skill is applied first
- Validate trajectory-specific overrides match H04 observations
- Ensure negative levels are clamped to 0

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Trajectory-specific rules take precedence over shared defaults when defined
- Unresolved comparison states (EQUAL for V1, LOW for V2, HIGH/LOW for V3) remain untested

## Output
The updated water levels of all four tanks [A, B, C, D] after applying trajectory-specific adjustments based on valve action and comparison state
