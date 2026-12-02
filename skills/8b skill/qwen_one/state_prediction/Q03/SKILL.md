

```markdown
# Skill: Rearrangement via Color-Specific Swaps

**Supported Rules:**
- **BOTH_LEFT (Same Color in Left Half):** Swap the two cards of the color with the two cards in the right half, moving them to the right half.
- **BOTH_RIGHT (Same Color in Right Half):** Swap the two cards of the color with the two cards in the left half, moving them to the left half.
- **SPLIT (Color Cards in Different Halves):** Swap the two cards of the color with each other, placing them in the same half (left if split left-right, right if split right-left).

**Applicability:**
- Applies to all keys (K1/G, K2/R, K3/B) based on their color assignments.
- Works across all trajectories, including both successful and failed episodes.

**Unresolved Cases:**
- **Edge Cases:** When cards are in positions that straddle the middle (e.g., position 3 and 4), the rule assumes they are split. However, the exact swapping logic (e.g., which card moves where) requires further observation to confirm.

**Example Trajectories:**
- **H03:** K3 (Blue) on BOTH_LEFT (positions 2,3) → moved to right half (positions 2,5).
- **H04:** K3 (Blue) on BOTH_RIGHT (positions 3,6) → moved to left half (positions 2,5).
- **H05:** K2 (Red) on BOTH_LEFT (positions 1,3) → swapped with right half cards.

**Note:** This skill assumes consistent swapping behavior across all instances, with the exact movement pattern inferred from observed transitions in successful and failed episodes.
```