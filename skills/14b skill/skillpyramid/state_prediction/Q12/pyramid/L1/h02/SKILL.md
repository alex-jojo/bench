---
name: state-prediction-q12-h02
description: |
  Skill for Instance Q12 with card-position-rearrangement delegation
---

# State Prediction Q12 (Revised)

## Purpose
Delegate card position rearrangement logic to the shared `card-position-rearrangement` skill while retaining unresolved edge cases for specific key-color interactions.

## When to Use
When executing key presses (K1, K2, K3) that require rearranging cards based on the inspection color's distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT), but with known ambiguities in K1's SPLIT behavior.

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, K3) with associated inspection color (B, G, R)
- Positions of the two cards matching the inspection color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid inspection color and branch type | provides: card position rearrangement based on key-color and branch]
2. For K3 (R), explicitly validate output against verified rules:
   - SPLIT: Confirm right R moves to front, left R to position 3
   - BOTH_LEFT: Verify both R cards are swapped to front positions
3. For K1 (B), document unresolved SPLIT behavior (inconsistent outcomes in Steps 4 and 6) and avoid relying on this pattern until further validation.

## Verification
- Confirm branch type matches inspected color card positions as determined by `card-position-rearrangement`
- Validate K3's rules align with the shared skill's output
- Explicitly acknowledge unresolved K1 SPLIT cases as documented in original analysis

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist (per `card-position-rearrangement` constraints)
- K1's SPLIT behavior remains unverified and should not be relied upon
- K2's G inspection rules are untested in this trajectory

## Output
A new queue state with cards rearranged according to the key's rule for the determined branch type, with K3 rules explicitly preserved for validation
