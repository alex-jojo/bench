---
name: state-prediction-q08-h09
description: |
  Applies key-specific card rearrangement rules using position-based logic
---

# Key-Specific Card Rearrangement Rules

## Purpose
Execute color-based card transformations for keys K1, K2, and K3 using position-specific logic to modify the queue state.

## When to Use
- When pressing a key (K1, K2, K3) associated with a specific color (G, R, B)
- When the queue contains exactly two cards of the target color
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) mapped to the pressed key
- Key identifier (K1, K2, or K3) for color mapping

## Workflow
1. **Determine Color**: Map the key to its assigned color (K1→G, K2→R, K3→B).
2. **Position Analysis**: [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis] to identify card positions and determine the case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
3. **Apply Key-Specific Transformation**:
   - **For K1 (Green)**:
     - **BOTH_LEFT**: Move the rightmost G card to position 6, left card remains.
     - **BOTH_RIGHT**: Move the leftmost G card to position 1, right card remains.
     - **SPLIT**: Move the left G card to position 1, right G card to position 6.
   - **For K2 (Red)**:
     - **BOTH_LEFT**: Move the rightmost R card to position 6, left card remains.
     - **BOTH_RIGHT**: Swap the leftmost R card (position 5) with the card at position 3.
     - **SPLIT**: Move the left R card to position 1, right R card to position 6.
   - **For K3 (Blue)**:
     - **BOTH_LEFT**: Move the rightmost B card to position 6, left card remains.
     - **BOTH_RIGHT**: Move the leftmost B card to position 1, right card remains.
     - **SPLIT**: Swap the left B card with position 2, and the right B card with position 4.

## Verification
- Confirm the target color's cards are in the correct positions before and after transformation.
- Validate that transformations follow the defined key-specific rules for the determined case.
- Ensure the queue length remains 6 cards.

## Constraints / Guardrails
- Requires exactly two cards of the target color.
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves).
- Key-specific rules override general position-based transformations.

## Output
- Modified queue state after applying key-specific transformations
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
