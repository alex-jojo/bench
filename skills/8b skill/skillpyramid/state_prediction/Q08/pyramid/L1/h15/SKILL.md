---
name: state-prediction-q08-h15
description: |
  Skill: Key-Specific Card Rearrangement Using Shared Position Logic
---

## Skill: Key-Specific Card Rearrangement Using Shared Position Logic

### Purpose
Apply color-specific card movement rules based on position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) using shared position analysis logic.

## When to Use
- When executing a key press (K1, K2, K3) associated with a specific color (G, R, B)
- When the queue contains exactly two cards of the target color
- When the color's cards are in positions 1-3 (left half) or 4-6 (right half)

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) mapped to the key (K1: G, K2: R, K3: B)
- Key identifier (K1, K2, or K3) for color mapping

## Workflow
1. **Determine Target Color**: Map key to color (K1→G, K2→R, K3→B).
2. **Position Analysis**: [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis] to identify positions and determine case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
3. **Apply Key-Specific Transformation**:
   - **K2 (R)**:
     - BOTH_LEFT: Move both R cards right by one position.
     - BOTH_RIGHT: Move both R cards left by one position.
     - SPLIT: Move both R cards left by one position.
   - **K3 (B)**:
     - BOTH_LEFT: Move both B cards right by one position.
     - BOTH_RIGHT: Move both B cards left by one position.
     - SPLIT: Move both B cards left by one position.
   - **K1 (G)**:
     - BOTH_LEFT: Move right G card to position 6.
     - BOTH_RIGHT: Move left G card to position 1.
     - SPLIT: Move left G card to position 1 and right G card to position 6.

## Verification
- Confirm position case determination matches shared logic.
- Validate that transformations follow key-specific rules.
- Ensure the queue length remains 6 cards.

## Constraints / Guardrails
- Requires exactly two cards of the target color.
- Does not modify non-target cards unless specified by key-specific rules.
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves).

## Output
- Modified queue state after applying key-specific transformations.
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
