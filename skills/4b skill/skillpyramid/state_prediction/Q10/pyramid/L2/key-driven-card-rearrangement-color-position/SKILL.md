---
name: key-driven-card-rearrangement-color-position
description: |
  A high-level framework for color-based card manipulation through positional branching, abstracting the common task schema of key-driven rearrangements.
---

# Key-Driven Card Rearrangement via Color-Position Branching

## Purpose
A generalized pattern for handling key presses (K1-G, K2-B, K3-R) by determining card rearrangements based on color-specific positional branching (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## When to Use
When a key press (K1, K2, or K3) is executed, and the two cards of the inspected color are in a defined positional branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six distinct cards (positions 1–6).
- The color assigned to the active key (K1: G, K2: B, K3: R).
- The positional branch of the two cards of the inspected color (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Workflow
1. **Identify the key and color**: Determine the active key (K1, K2, or K3) and its associated color (G, B, or R).
2. **Assess positional branch**: Check the positions of the two cards of the inspected color:
   - BOTH_LEFT: Both cards in positions 1–3.
   - BOTH_RIGHT: Both cards in positions 4–6.
   - SPLIT: One card in each half (positions 1–3 and 4–6).
3. **Apply color-specific rule**: Execute the rearrangement rule defined by the key and branch (e.g., swap, move, or reposition cards).
4. **Execute action**: Perform the rearrangement based on the rule, ensuring the queue reflects the new card positions.

## Verification
- Confirm that the key press adheres to the color and positional rules.
- Validate that the rearrangement results in the expected card positions for the given branch and key.

## Constraints / Guardrails
- The same key and branch always use the same rearrangement rule across all instances.
- Rules for untested branches (e.g., K3 in BOTH_LEFT) are not defined and rely on lower-level skills.
- The abstract skill does not enforce specific actions but delegates to lower-level skills for implementation.

## Output
A generalized framework ensuring color-based key presses are applied according to positional branching, with lower-level skills handling the specific rearrangement logic.
