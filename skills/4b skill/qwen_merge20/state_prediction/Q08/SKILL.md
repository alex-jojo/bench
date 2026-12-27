

# Key Press Rearrangement Rules for Q08 Instance

## Application Procedure

Before each press, determine the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the chosen key based on the positions of the target color's cards. Apply the corresponding rule to rearrange the cards:

1. **For K1 (Green):**
   - **BOTH_LEFT**: Move both G cards to the left half (positions 1–3). If they are already in the left half, swap their positions if needed.
   - **BOTH_RIGHT**: Swap the first G card in the second half (positions 4–6) with the card immediately before it.
   - **SPLIT**: Move the **right G card** to the end of the queue (position 6). If the right G card is already in the right half, leave it unchanged unless the rule specifies movement.

2. **For K2 (Red):**
   - **BOTH_LEFT**: Swap the two R cards and move one to the right half (positions 4–6). If both are already in the left half, swap their positions.
   - **BOTH_RIGHT**: No change (cards remain in the right half).
   - **SPLIT**: Swap the two R cards between the left and right halves, maintaining their relative order.

3. **For K3 (Blue):**
   - **BOTH_LEFT**: Move both B cards to the left half (positions 1–3). If they are already in the left half, swap their positions if needed.
   - **BOTH_RIGHT**: Move both B cards to the right half (positions 4–6). If they are already in the right half, swap their positions if needed.
   - **SPLIT**: Move the **right B card** to the front of the queue (position 1). If the right B card is already in the right half, leave it unchanged unless the rule specifies movement.

---

## Conditional Rules

- **K1 (G)**:
  - **BOTH_RIGHT**: Swap the first G card in the second half with the card immediately before it. Example: G55 (position 4) moves to position 5, while G12 remains at position 6.
  - **SPLIT**: Move the right G card to the end. Example: G cards at positions 2 and 6 (split) → G6 moves to position 6, G2 moves to position 3.

- **K2 (R)**:
  - **BOTH_LEFT**: Swap R cards and move one to the right half. Example: R cards at positions 1 and 3 → R3 moves to position 4, R1 moves to position 2.
  - **SPLIT**: Swap R cards between halves. Example: R cards at positions 2 and 5 → R2 moves to position 4, R5 moves to position 3.

- **K3 (B)**:
  - **SPLIT**: Move the right B card to the front. Example: B cards at positions 3 and 6 (split) → B6 moves to position 1, B3 moves to position 4.

---

## Unresolved Cases

1. **K1 (G)**:
   - **SPLIT**: Conflicting rules exist. Some sources suggest moving the right G card to the end, while others indicate no change or movement to the left half. Further testing is needed to resolve this ambiguity.

2. **K2 (R)**:
   - **SPLIT**: Some sources suggest swapping R cards between halves, while others indicate no change or specific positional swaps. The rule for SPLIT is not consistently applied across all scenarios.

3. **K3 (B)**:
   - **BOTH_LEFT**: Some sources suggest moving B cards to the left half, while others indicate no change if they are already in the left half. This requires further validation.

---

## Supported Rules

- **K1 (G)**:
  - **BOTH_RIGHT**: Swap the first G card in the second half with the card immediately before it.
  - **SPLIT**: Move the right G card to the end.

- **K2 (R)**:
  - **BOTH_LEFT**: Swap R cards and move one to the right half.
  - **SPLIT**: Swap R cards between halves.

- **K3 (B)**:
  - **SPLIT**: Move the right B card to the front.

---

## Evidence

- **K1 (G)**: Trajectory H01 confirms the rule for BOTH_RIGHT by swapping G55 (position 4) with G12 (position 6). H04 and H20 support the rule for SPLIT by moving the right G card to the end.
- **K2 (R)**: Trajectory H01 and H03 confirm the rule for BOTH_LEFT by swapping R cards. H06 and H17 support the rule for SPLIT by swapping R cards between halves.
- **K3 (B)**: Trajectory H01 and H04 confirm the rule for SPLIT by moving the right B card to the front. H02 and H03 support the rule for SPLIT by moving the right B card to the front.

---

## Notes

- **Terminal Reward**: A press that leaves the queue unchanged still costs one action. Reaching a recorded target ends the attempt with reward 1.
- **Unverified Possibilities**: Some rules (e.g., K1 in SPLIT, K2 in SPLIT) are not consistently applied across all scenarios and require further testing.