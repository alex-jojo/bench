---
name: state-prediction-q07-h10
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07 with Reused Card Halves Operation
---

# Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

## Purpose
Define key-specific card movement rules for instance Q07, delegating split-case operations to the reusable `card-halves-rearrangement` skill.

## When to Use
- When applying key-specific rules for K1 (Blue), K2 (Red), or K3 (Green) in instance Q07.
- When handling split cases (one card in each half) for any key, delegate to `card-halves-rearrangement`.

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The pressed key (K1, K2, or K3) and its associated color (B, R, or G).
- The split status of the target color's cards (one in each half).

## Workflow
1. **Identify Key and Color**: Determine the pressed key and its associated color (K1: Blue, K2: Red, K3: Green).
2. **Check Card Positions**:
   - For **K1 (Blue)**: 
     - If **BOTH_LEFT**, move both B cards to positions 4–6.
     - If **SPLIT**, trigger [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping].
   3. For **K2 (Red)**:
     - If **BOTH_RIGHT**, move both R cards to positions 1–3.
     - If **SPLIT**, trigger [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping].
   4. For **K3 (Green)**:
     - If **SPLIT**, trigger [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping] (no effect).
     - If **BOTH_LEFT** or **BOTH_RIGHT**, do nothing.
3. **Update Queue**: Apply the movement rules or reuse the shared operation to generate the new state.

## Verification
- Confirm the target color's cards are in the correct half after operation.
- Ensure the queue maintains six distinct cards in order.
- Validate that split cases invoke the shared `card-halves-rearrangement` skill.

## Constraints / Guardrails
- Only applicable to instance Q07 and its defined rules.
- Does not handle unobserved cases (e.g., K1 BOTH_RIGHT, K2 BOTH_LEFT, K3 BOTH configurations).
- Relies on `card-halves-rearrangement` for split-case logic.

## Output
- A new queue state reflecting the applied key-specific rule or shared split-case operation.
