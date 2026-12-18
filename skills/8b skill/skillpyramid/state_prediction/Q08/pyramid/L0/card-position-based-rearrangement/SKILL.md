---
name: card-position-based-rearrangement
description: |
  Determines card positions for a color and applies position-specific transformations (BOTH_LEFT/BOTH_RIGHT/SPLIT) to rearrange the queue
---

# Card Position-Based Rearrangement Logic

## Purpose
Identify the positions of a color's cards and apply deterministic transformations based on their relative placement (both in left half, both in right half, or split).

## When to Use
- Before pressing a key associated with a specific color (G, R, B)
- When the queue contains exactly two cards of the target color
- When the color's cards are in positions 1-3 (left half) or 4-6 (right half)

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B)
- Key identifier (K1, K2, or K3) for color mapping

## Workflow
1. **Identify Positions**: Locate both cards of the target color in the queue.
2. **Determine Case**:
   - **BOTH_LEFT**: Both cards in positions 1-3
   - **BOTH_RIGHT**: Both cards in positions 4-6
   - **SPLIT**: One card in each half
3. **Apply Transformation**:
   - **BOTH_LEFT**: Move right card to position 6, left card remains
   - **BOTH_RIGHT**: Move left card to position 1, right card remains
   - **SPLIT**: Move left card to position 1, right card to position 6

## Verification
- Confirm positions of target color cards before and after transformation
- Validate that transformations follow the defined case rules
- Ensure the queue length remains 6 cards

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Does not modify non-target cards unless specified by higher-level rules
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves)

## Output
- Modified queue state after applying position-specific transformation
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
