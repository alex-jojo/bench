---
name: state-prediction-q01-h13
description: |
  Skill: Card Rearrangement via Color Key Presses
---

```markdown
## Skill: Card Rearrangement via Color Key Presses

### Supported Rules
1. **BOTH_LEFT (both cards in positions 1–3):**
   - Pressing the key for the color moves the **right card to the end of the queue** (position 6), while the **left card remains in its original position**.
   - Example: Pressing `K3` (color G) when G cards are at positions 1 and 2 moves G9 (position 1) to position 6 and G5 (position 2) stays at 1.

2. **BOTH_RIGHT (both cards in positions 4–6):**
   - Pressing the key swaps the positions of the two cards, moving the **left card to the left end of the right half** (position 4) and the **right card to the right end** (position 6).
   - Example: Pressing `K1` (color R) when R cards are at positions 4 and 5 swaps them to positions 4 and 6.

3. **SPLIT (cards in separate halves):**
   - Pressing the key moves the **right card to the end of the queue** (position 6), leaving the left card in place.
   - Example: Pressing `K3` (color G) when G cards are at positions 1 and 4 moves G9 (position 4) to 6, while G5 (position 1) stays.

### Applicability
- **BOTH_LEFT and BOTH_RIGHT** cases: The key press swaps or moves cards based on their initial positions.
- **SPLIT** cases: Only the right card is affected, moving to position 6.

### Unresolved Cases
- **BOTH_LEFT for K2 (B):** The third step shows B56 (position 2) remaining in place while B16 (position 3) moves to 6, which aligns with the rule but contradicts the first step's behavior for K3 (G). This may indicate a color-specific rule or an exception not observed in this trajectory.

### Evidence
- Trajectory `H13` demonstrates consistent behavior for `K3` and `K1` in BOTH_LEFT/BOTH_RIGHT cases, but `K2` in BOTH_LEFT shows a potential inconsistency. The split case for `K2` (no change) suggests the rule depends on card positions relative to the end.
```
