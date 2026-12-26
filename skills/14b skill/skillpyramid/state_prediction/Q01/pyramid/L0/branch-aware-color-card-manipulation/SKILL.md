---
name: branch-aware-color-card-manipulation
description: |
  High-level schema for branch-aware card manipulation using color-specific rules and position-dependent transformations.
---

# Branch-Aware Color Card Manipulation

## Purpose
Define a unified task schema for manipulating card queues based on color inspection, branch classification (BOTH_LEFT/BOTH_RIGHT/SPLIT), and key-specific transformation rules for K1/K2/K3.

## When to Use
When executing card rearrangement tasks where operations depend on the spatial distribution of inspected color cards (red/blue/green) and the key pressed (K1/K2/K3).

## Inputs / Expected Context
- A queue of six distinct cards with two cards of each color (R, B, G)
- Inspection color mapping (K1: R, K2: B, K3: G)
- Current queue state with card positions

## Workflow
1. For the chosen key, identify the two cards of the inspected color in the queue
2. Classify the branch:
   - BOTH_LEFT: both cards in positions 1-3
   - BOTH_RIGHT: both cards in positions 4-6
   - SPLIT: one card in each half
3. Apply position-specific transformation rules for the key-color combination:
   - Swap or move operations based on branch and color-specific logic
   - Rules vary per key and branch but follow consistent positional patterns (e.g., moving cards to front/end, swapping within halves)

## Verification
- Confirm branch classification matches card positions
- Validate that the applied transformation aligns with the key-color rule set
- Ensure queue state updates correctly reflect the operation

## Constraints / Guardrails
- Specific rules for each key-branch combination must be defined in lower-level skills
- Positional indexing remains 1-based (positions 1-6)
- Unresolved cases require fallback behaviors or further testing

## Output
A modified queue state resulting from the branch-aware transformation operation, maintaining two cards of each color
