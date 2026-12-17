

### Skill: Rearrangement Rules for Keys K1, K2, and K3

**Supported Rules:**
1. **BOTH_LEFT (Color in positions 1–3):**
   - **K1 (G):** Swap the two G cards with the two cards in the right half (positions 4–6).
   - **K2 (R):** Swap the two R cards with the two cards in the right half.
   - **K3 (B):** Swap the two B cards with the two cards in the right half.

2. **BOTH_RIGHT (Color in positions 4–6):**
   - **K1 (G):** Swap the two G cards with the two cards in the left half (positions 1–3).
   - **K2 (R):** Swap the two R cards with the two cards in the left half.
   - **K3 (B):** Swap the two B cards with the two cards in the left half.

3. **SPLIT (One card in left, one in right):**
   - **K1 (G):** Move the left G card to the right half and the right G card to the left half.
   - **K2 (R):** Move the left R card to the right half and the right R card to the left half.
   - **K3 (B):** Move the left B card to the right half and the right B card to the left half.

**Applicability:**
- The rules apply based on the positions of the cards of the key's color before the press.
- **Unresolved Cases:** When the key's color has one card in the left and one in the right (SPLIT), the exact swapping order may vary slightly depending on the specific queue configuration, but the general pattern of moving cards between halves holds.

**Examples:**
- **H03 (K3, BOTH_LEFT):** B cards in positions 2 and 3 (left) were swapped with cards in the right half (positions 4–6).
- **H01 (K2, BOTH_LEFT):** R cards in positions 1 and 2 (left) were swapped with cards in the right half (positions 4–6).
- **H04 (K3, SPLIT):** B cards in positions 3 (left) and 6 (right) were swapped, moving the left B to the right and the right B to the left.

**Note:** This skill is derived from observed patterns in the trajectories, focusing on consistent swaps between halves based on the key's color and the initial positions of its cards. Unresolved variations in SPLIT cases may require further observation.