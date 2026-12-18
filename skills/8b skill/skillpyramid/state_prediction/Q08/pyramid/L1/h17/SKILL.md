---
name: state-prediction-q08-h17
description: |
  Skill: Rearrangement Rules for Keys Based on Observed Trajectory with Position-Based Logic
---

# Rearrangement Rules for Keys Based on Observed Trajectory with Position-Based Logic

## Purpose
Apply key-specific transformations to the queue based on the positional configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT) of target colors, using a shared card-position analysis capability.

## When to Use
- When executing key presses (K1/K2/K3) with known color mappings (G/R/B)
- When the queue contains exactly two cards of the target color
- After determining the positional configuration via card-position analysis

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target color (G, R, or B) mapped to the key (K1/K2/K3)
- Precomputed positional configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT) from card-position analysis

## Workflow
1. [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
2. Based on the determined case (BOTH_LEFT/BOTH_RIGHT/SPLIT), apply key-specific transformations:
   - For **K2 (R)**: Shift both R cards right by one in BOTH_LEFT; move both to left half in SPLIT.
   - For **K1 (G)**: Move leftmost G card to front in BOTH_RIGHT.
   - For **K3 (B)**: Rotate first three cards right by one in BOTH_RIGHT.

## Verification
- Confirm positional configuration matches the determined case
- Validate transformations follow key-specific rules
- Ensure queue length remains 6 cards and target color cards are correctly positioned

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Does not modify non-target cards unless specified by higher-level rules
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves)

## Output
- Modified queue state after applying position-specific transformation
- [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
