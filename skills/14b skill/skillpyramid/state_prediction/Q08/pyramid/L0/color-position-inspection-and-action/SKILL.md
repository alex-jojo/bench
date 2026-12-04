---
name: color-position-inspection-and-action
description: |
  Lower-level atomic skill for inspecting card positions and applying configuration-based rules
---

# Color Position Inspection and Action

## Purpose
Inspect the positions of the two cards of the assigned color (G for K1, R for K2, B for K3), determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT), and apply a predefined swap/move rule specific to that configuration and key.

## When to Use
Use when a key press needs to be determined based on the spatial arrangement of the two cards of the assigned color.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Predefined rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. Identify the two cards of the assigned color based on the key (K1: G, K2: R, K3: B).
2. Determine their spatial configuration:
   - BOTH_LEFT: Both cards in positions 1–3
   - BOTH_RIGHT: Both cards in positions 4–6
   - SPLIT: One card in positions 1–3, one in positions 4–6
3. Apply the predefined rule for the key and configuration (e.g., K1 with SPLIT swaps positions 1 and 4).

## Verification
- Confirm that the correct pair of cards for the assigned color was identified.
- Verify that the spatial configuration was accurately determined.
- Ensure the rule for the key and configuration was applied as specified.

## Constraints / Guardrails
- Specific rules for each key and configuration are instance-specific and must be defined externally.
- The same key and configuration always apply the same rule (no variability within a single instance).
- Unresolved cases (e.g., untested configurations) should be explicitly noted and avoided unless validated.

## Output
- A determined action (swap/move rule) based on the key and configuration of the assigned color cards.

[reuse skill: color-position-inspection-and-action | when: configuration detection | provides: position-based rule application]
