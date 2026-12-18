---
name: state-prediction-q08-h04
description: |
  Applies key-specific rearrangement rules using position-based transformations
---

# Key-Specific Rearrangement Rules for Q08

## Purpose
Execute color-based queue transformations for K1 (Green), K2 (Red), and K3 (Blue) using position-specific logic.

## When to Use
- When applying key presses for color-based card rearrangement
- When the queue contains exactly two cards of the target color (G, R, or B)
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split across halves

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target key (K1, K2, or K3) mapping to a color (G, R, B)
- Color-position relationship determined by [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]

## Workflow
1. **Identify Key-Color Mapping**: Map K1→G, K2→R, K3→B based on inspection_colors.
2. **Detect Card Positions**: Use [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis] to find both cards of the target color.
3. **Classify Position Case**:
   - **BOTH_LEFT**: Both cards in positions 1-3
   - **BOTH_RIGHT**: Both cards in positions 4-6
   - **SPLIT**: One card in each half
4. **Apply Key-Specific Transformation**:
   - **K1 (Green)**: Follow [reuse skill: card-position-based-rearrangement | when: BOTH_LEFT | provides: position-specific transformation] for all cases
   - **K2 (Red)**: Follow [reuse skill: card-position-based-rearrangement | when: BOTH_LEFT | provides: position-specific transformation] for all cases
   - **K3 (Blue)**: [reuse skill: card-position-based-rearrangement | when: BOTH_LEFT | provides: position-specific transformation] (unresolved cases require further testing)

## Verification
- Confirm position case classification matches [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
- Validate transformation follows defined case rules for the key
- Ensure queue length remains 6 cards after transformation

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Cannot be used for colors with fewer/more than two cards
- Unresolved cases for K3 require additional testing

## Output
- Modified queue state after applying key-specific position transformations
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
