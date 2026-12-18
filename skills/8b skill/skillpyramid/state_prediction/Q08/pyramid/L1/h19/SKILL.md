---
name: state-prediction-q08-h19
description: |
  Key-Specific Rearrangement Rules for Q08 Using Shared Position Logic
---

# Key-Specific Rearrangement Rules for Q08 Using Shared Position Logic

## Purpose
Apply color-specific transformation rules based on shared card position analysis to modify the queue state for Q08.

## When to Use
- When executing key actions (K1, K2, K3) associated with specific colors (G, R, B)
- When the queue contains exactly two cards of the target color
- When position-based transformations are required for observed cases (BOTH_LEFT/BOTH_RIGHT/SPLIT)

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) mapped to key (K1→G, K2→R, K3→B)
- Key identifier (K1, K2, or K3) for color mapping

## Workflow
1. **Identify Target Color**: Map key to color (K1→G, K2→R, K3→B).
2. **Determine Position Case**: 
   - [reuse skill: card-position-based-rearrangement | when: position-case-determined | provides: case-specific-rearrangement]
3. **Validate Transformation**: Confirm positions of target color cards before and after transformation.
4. **Ensure Queue Integrity**: Verify the queue length remains 6 cards.

## Verification
- Confirm positions of target color cards before and after transformation.
- Validate that transformations follow the shared case rules.
- Ensure the queue length remains 6 cards.

## Constraints / Guardrails
- Requires exactly two cards of the target color.
- Does not modify non-target cards unless specified by higher-level rules.
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves).

## Output
- Modified queue state after applying position-specific transformation
