---
name: rearrangement-rules-for-keys-k1-k2-k3
description: |
  Unified rules for rearranging card positions based on color and position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for keys K1 (Blue), K2 (Red), and K3 (Green)
---

# Rearrangement Rules for Keys K1, K2, K3

## Purpose
Define consistent behavior for key presses based on color position cases, unifying observed patterns across multiple trajectories.

## When to Use
- When applying key presses (K1, K2, K3) to manipulate card positions in a queue of six distinct cards.
- When the color inspected by the key (B for K1, R for K2, G for K3) has two cards in specific positional relationships.

## Inputs / Expected Context
- A queue of six distinct cards with IDs and colors (R, B, G).
- Inspection_colors map: {"K1": "B", "K2": "R", "K3": "G"}.
- The color of interest for the key must have exactly two cards in the queue.

## Workflow
1. **Identify Position Case**:
   - **BOTH_LEFT**: Both cards in positions 1-3.
   - **BOTH_RIGHT**: Both cards in positions 4-6.
   - **SPLIT**: One card in 1-3, one in 4-6.

2. **Apply Key-Specific Rules**:
   - **K1 (Blue)**:
     - **BOTH_LEFT**: No change (observed in H05, H18).
     - **BOTH_RIGHT**: Move left B to position 1 (H01, H04, H11).
     - **SPLIT**: Move left B to position 2, right B to position 5 (H01, H07, H14); or move left B to position 6 (H05).
   - **K2 (Red)**:
     - **BOTH_LEFT**: Move right R to position 4 (H02, H08).
     - **BOTH_RIGHT**: Swap right R with left half's last card (H06, H14).
     - **SPLIT**: Swap R cards (H02, H04, H08, H14); or move left R to position 2 (H06).
   - **K3 (Green)**:
     - **BOTH_LEFT**: Move right G to position 6 (H01, H05, H11).
     - **BOTH_RIGHT**: Move left G to position 1 (H01, H04, H11).
     - **SPLIT**: Move left G to position 2, right G to position 5 (H01, H07, H14); or move right G to position 6 (H05).

3. **Handle Unresolved Cases**:
   - For **BOTH_LEFT** or **BOTH_RIGHT** in K1/K3, no consistent pattern observed (H05, H18).
   - For **SPLIT** in K2, inconsistent behavior noted (H06, H14).

## Verification
- Confirm position changes match the expected case (e.g., K1 moving left B to position 1 in BOTH_RIGHT).
- Validate terminal reward (0/1) aligns with rule application (H03, H17).

## Constraints / Guardrails
- Rules apply only to the inspected color (B/R/G for K1/K2/K3).
- Unobserved cases (e.g., K2 in BOTH_LEFT) may behave differently.
- Actions cost one press regardless of queue change.

## Output
- A new queue state reflecting the applied rearrangement based on the key's color and position case.
