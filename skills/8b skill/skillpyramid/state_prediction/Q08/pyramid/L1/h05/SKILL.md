---
name: state-prediction-q08-h05
description: |
  Apply key-specific rearrangement rules using position-based analysis from a shared skill
---

# Key-Specific Rearrangement with Position-Based Logic

## Purpose
Apply color-specific rearrangement rules using a shared position-based logic to transform card positions based on key presses for K1 (G), K2 (R), and K3 (B).

## When to Use
- When executing actions for keys K1, K2, or K3
- When the queue contains exactly two cards of the target color (G, R, or B)
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split across halves

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Target key (K1, K2, or K3) mapping to a color (G, R, or B)
- Action trigger (press) for the key

## Workflow
1. **Identify Color**: Map the key to its color (K1→G, K2→R, K3→B).
2. **Reuse Position Logic**: Use [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis] to determine the card positions and case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
3. **Apply Key-Specific Rules**:
   - **K2 (R)**: 
     - **BOTH_RIGHT → SPLIT**: Move left R card to position 1, right R card remains (e.g., positions 4→1, 5→5).
     - **Unresolved**: If both R cards remain in right half (e.g., step 7), verify if the queue is already in a terminal state.
   - **K1 (G)**: 
     - **SPLIT → LEFT_SWAP**: Move left G card to position 1, right G card to position 6 (e.g., positions 2→1, 6→6).
     - **Unresolved**: If G cards remain in split positions (e.g., step 4), check for conflicting card movements.
   - **K3 (B)**: 
     - **BOTH_RIGHT → SPLIT**: Move left B card to position 1, right B card remains (e.g., positions 4→1, 6→6).
     - **Unresolved**: If both B cards remain in right half (e.g., step 3), validate if the rule applies only to specific card orders.
4. **Update Queue**: Apply transformations as per the shared logic and key-specific overrides.

## Verification
- Confirm the shared skill's position analysis matches the queue state.
- Validate that transformations align with the key's documented rules (e.g., K2's BOTH_RIGHT → SPLIT).
- Ensure unchanged queues (e.g., step 7) are treated as valid actions without altering the state.

## Constraints / Guardrails
- Requires exactly two cards of the target color for position analysis.
- Cannot override the shared skill's transformation logic unless explicitly documented (e.g., K1's LEFT_SWAP).
- Does not modify non-target cards unless specified by higher-level rules.

## Output
- Modified queue state after applying key-specific transformations
