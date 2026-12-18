---
name: state-prediction-q08-h08
description: |
  Skill: Key-Specific Rearrangement Rules for K1, K2, K3 using shared position analysis
---

# Key-Specific Rearrangement Rules for K1, K2, K3

## Purpose
Apply color-position-based transformations for keys K1 (G), K2 (R), and K3 (B) using shared position analysis logic.

## When to Use
- When executing key presses for K1, K2, or K3 in trajectory H08
- After confirming the queue contains exactly two cards of the target color
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color mapping: K1→G, K2→R, K3→B
- Key identifier (K1, K2, or K3)

## Workflow
1. [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. **For K3 (B) in BOTH_LEFT**: Swap non-B cards in positions 2 and 6
3. **For K1 (G) in BOTH_RIGHT**: Move leftmost G card to position 1
4. **For K2 (R) in SPLIT**: Move left R card to position 1, right R card to position 6

## Verification
- Confirm position analysis matches the shared skill's case classification
- Validate that transformations follow the defined key-specific rules
- Ensure the queue length remains 6 cards

## Constraints / Guardrails
- Requires exactly two cards of the target color (G/R/B)
- Cannot be used when the color's cards are in ambiguous positions
- Key-specific rules override shared skill's default transformations

## Output
- Modified queue state after applying key-specific rearrangement
