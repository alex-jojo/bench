---
name: position-based-rearrangement
description: |
  Framework for identifying card position cases (split, both-left, both-right) and applying standardized movement rules
---

## Purpose
Detect card position cases and apply standardized movement rules for split, both-left, and both-right scenarios.

## When to Use
When determining the rearrangement of cards based on their relative positions in the queue.

## Inputs / Expected Context
- Queue of six distinct cards with positions 1 through 6
- Color identifier (R, B, or G)
- Case type (split, both-left, both-right)

## Workflow
1. Identify card positions relative to halves:
   - Split: One card in positions 1–3, one in 4–6
   - Both-left: Both cards in positions 1–3
   - Both-right: Both cards in positions 4–6
2. Apply movement rules based on case type:
   - Split: Move left card to next position in right half, right card to left half
   - Both-left: Move right card to right half
   - Both-right: Move left card to left half
3. [reuse skill: position-based-rearrangement | when: case identified | provides: position-based movement logic]

## Verification
Confirm card positions match expected rearrangement patterns for the identified case.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

## Output
Rearranged queue with cards moved according to position-based rules for the identified case.
