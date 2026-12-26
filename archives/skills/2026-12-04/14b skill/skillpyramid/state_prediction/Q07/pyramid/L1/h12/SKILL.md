---
name: state-prediction-q07-h12
description: |
  Provisional Skill for Instance Q07 with color-position logic delegated
---

# Provisional Skill for Instance Q07

## Purpose
Execute key-specific transformations based on observed color-position patterns while preserving trajectory-specific constraints.

## When to Use
When executing key presses in trajectory H12 where color-position rules have been explicitly observed.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key press action (K1, K2, or K3)
- Inspection color mapped to the chosen key (B for K1, R for K2, G for K3)

## Workflow
1. Identify the inspection color based on the chosen key (K1: B, K2: R, K3: G)
2. [reuse skill: color-positional-rearrangement | when: inspection color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT) | provides: rearranged queue]
3. For K1 (B): Apply the observed rule only when both B cards are in the left half (positions 1–3)
4. For K2 (R): Apply the observed rule only when R cards are split (one in left, one in right)
5. For K3 (G): Apply the observed rule only when both G cards are in the right half (positions 4–6)

## Verification
- Confirm the H12 example transformation: [B65, R50, B13, R62, G52, G56] → [R62, B65, R50, B13, G52, G56] after K1
- Validate the K3 rotation example: [R62, B65, R50, B13, G52, G56] → [R62, B65, R50, G52, G56, B13] after K3

## Constraints / Guardrails
- Only applies to trajectory H12 and its specific observed patterns
- Does not handle untested scenarios (e.g., K1 with split B cards)
- K2's exact position-swapping pattern requires further validation

## Output
Queue state modified according to the observed transformation rules for trajectory H12
