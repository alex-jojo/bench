---
name: state-prediction-q08-h07
description: |
  Skill: Rearrangement Rules for Keys Based on Trajectory H07 (using shared position-based logic)
---

## Purpose
Apply position-based rearrangement rules for keys K1, K2, K3 using the shared card-position-based-rearrangement logic.

## When to Use
- When applying key-specific rearrangement rules based on color and position
- When the queue contains exactly two cards of the target color (G, R, or B)

## Inputs / Expected Context
- Current queue state
- Target color (G, R, or B)
- Key identifier (K1, K2, or K3)

## Workflow
1. **Identify Target Color and Key**: Determine the color associated with the key (K1: G, K2: R, K3: B).
2. **Determine Card Positions**: Use [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis] to locate both cards of the target color.
3. **Apply Position-Specific Transformation**: Based on the case (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the shared skill, apply the corresponding transformation.

## Verification
- Confirm that the transformation follows the shared skill's logic for the identified case.
- Ensure the queue length remains 6 cards.

## Constraints / Guardrails
- Requires exactly two cards of the target color.
- Cannot be used when the color's cards are in ambiguous positions.

## Output
- Modified queue state after applying position-specific transformation
