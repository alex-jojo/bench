

### Skill for Q02: Key Press Rearrangement Rules

**Supported Rules:**

- **K1 (Blue):**
  - **BOTH_LEFT**: Swap the non-blue cards in positions 2 and 5 (e.g., H01).
  - **SPLIT**: Move the left blue card to position 1 and the right blue card to position 2 (e.g., H07, H17).
  - **BOTH_RIGHT**: Swap the non-blue cards in positions 4 and 3 (unconfirmed, no clear examples).

- **K2 (Green):**
  - **BOTH_LEFT**: Swap the non-green cards in positions 3 and 4 (e.g., H02).
  - **SPLIT**: Move the left green card to position 1 and the right green card to position 2 (e.g., H19).
  - **BOTH_RIGHT**: Swap the non-green cards in positions 4 and 5 (e.g., H18).

- **K3 (Red):**
  - **BOTH_LEFT**: Swap the non-red cards in positions 2 and 5 (e.g., H03).
  - **SPLIT**: Move the left red card to position 1 and the right red card to position 2 (e.g., H07).
  - **BOTH_RIGHT**: Swap the non-red cards in positions 4 and 3 (unconfirmed, no clear examples).

**Applicability:**
- These rules are derived from trajectories where the key press caused predictable swaps or movements of non-target cards when the target color cards were in the same half (BOTH_LEFT or BOTH_RIGHT) or split (SPLIT).
- **Unresolved Cases**: Rules for K1 and K3 when target cards are in BOTH_RIGHT are not confirmed due to insufficient evidence. Further data would be needed to validate these cases.

**Examples:**
- **H01 (K1, BOTH_LEFT)**: Swapped G79 (pos2) and G68 (pos5).
- **H02 (K2, BOTH_LEFT)**: Swapped B89 (pos3) and B24 (pos4).
- **H03 (K3, BOTH_LEFT)**: Swapped G64 (pos2) and B65 (pos5).
- **H07 (K1, SPLIT)**: Moved B72 (pos1) and B56 (pos4) to positions 1 and 2.
- **H19 (K3, SPLIT)**: Moved R21 (pos1) and R28 (pos4) to positions 1 and 2.

**Counterexamples:**
- **H18 (K3, BOTH_RIGHT)**: No clear rule applies, as the effect is ambiguous.
- **H12 (K3, BOTH_RIGHT)**: No consistent pattern observed for non-red card swaps.

This skill should guide key presses based on the position of the target color cards, prioritizing cases with confirmed rules and acknowledging unresolved scenarios.