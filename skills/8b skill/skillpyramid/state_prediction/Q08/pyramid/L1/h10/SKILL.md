---
name: state-prediction-q08-h10
description: |
  Skill: Card Rearrangement Rules for K1, K2, K3 with position-based logic reuse
---

# Skill: Card Rearrangement Rules for K1, K2, K3

## Purpose
Apply color-specific card rearrangement rules for keys K1 (G), K2 (R), and K3 (B) using position-based transformations.

## When to Use
- When executing a press action for K1, K2, or K3
- When the queue contains exactly two cards of the target color (G, R, or B)
- When the color's cards are in positions 1-3 (left half) or 4-6 (right half)

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Key identifier (K1, K2, or K3) for color mapping
- Target color (G, R, or B) based on key

## Workflow
1. **Determine Target Color**: Map key to color (K1→G, K2→R, K3→B).
2. **Check Card Positions**: [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: position-based-rearrangement] to identify positions and apply transformations.
3. **Apply Transformation**: Follow the defined case rules (BOTH_LEFT, BOTH_RIGHT, SPLIT) from the referenced skill.

## Verification
- Confirm positions of target color cards before and after transformation
- Validate that transformations follow the defined case rules
- Ensure the queue length remains 6 cards

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves)
- Delegates position analysis to the shared skill

## Output
- Modified queue state after applying position-specific transformation
