---
name: state-prediction-tk10-h19
description: |
  Skill: Valve Effects from Trajectory H19 with shared adjustment logic
---

# Valve Effects from Trajectory H19

## Purpose
Apply trajectory-specific valve effects for H19 by delegating tank comparison and level adjustment to a shared mechanism, while retaining trajectory-specific rules for untested cases.

## When to Use
When processing valve actions from trajectory H19, particularly for V1 (A/B) and V3 (C/D) where specific effects are observed, and for V2 (B/C) where effects are partially defined.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action occurs | provides: tank level adjustments based on comparison state]
2. If the valve is V2 and the comparison result was LOW (B < C), apply the observed effect: **D +1**
   - *Note:* This is untested for EQUAL or HIGH states and may require additional validation

## Verification
- Confirm that the shared adjustment logic correctly implements the comparison and level change rules for the valve
- Validate that trajectory-specific overrides (e.g., V2 LOW → D+1) are applied when observed
- Ensure no tank levels fall below 0 after adjustments

## Constraints / Guardrails
- V2 (B/C) HIGH and EQUAL states are untested in H19 and may require further validation
- V3 (C/D) EQUAL/LOW states are not defined in H19 and may rely on shared logic
- Single-trajectory data limits generalization of effects beyond observed cases

## Output
The updated water levels of all four tanks [A, B, C, D] after applying trajectory-specific adjustments and shared comparison logic
