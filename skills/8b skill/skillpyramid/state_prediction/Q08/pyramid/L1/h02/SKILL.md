---
name: state-prediction-q08-h02
description: |
  Skill: Key-Specific Rearrangement Rules with Position-Based Logic
---

# Key-Specific Rearrangement Rules with Position-Based Logic

## Purpose
Apply deterministic transformations to card positions based on color distribution (BOTH_LEFT/BOTH_RIGHT/SPLIT) and key-specific rules for G, R, or B.

## When to Use
- After identifying card positions via color-position-check
- When the queue contains exactly two cards of the target color
- For key-specific transformations (K1: G, K2: R, K3: B)

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B)
- Key identifier (K1, K2, or K3) for color mapping
- Result of card-position-analysis from card-position-based-rearrangement

## Workflow
1. [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. Apply key-specific transformation rules based on the determined case (BOTH_LEFT/BOTH_RIGHT/SPLIT):
   - **K1 (G):** 
     - BOTH_LEFT → Move right G card to position 6
     - SPLIT → Move left G card to right half
     - BOTH_RIGHT → No change
   - **K2 (R):** 
     - BOTH_LEFT → Move both R cards to right half
     - BOTH_RIGHT → No change
     - SPLIT → Unresolved
   - **K3 (B):** 
     - SPLIT → Move right B card to front, left B card to left half
     - BOTH_LEFT → Move right B card to right half
     - BOTH_RIGHT → Unresolved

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
