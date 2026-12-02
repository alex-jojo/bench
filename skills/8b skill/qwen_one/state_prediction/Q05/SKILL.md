

```markdown
## Reusable Skill for Queue Rearrangement

### Supported Rules
For each key press, the action swaps the two cards of the assigned color with the first two cards in the opposite half of the queue, based on their current positions:

1. **BOTH_LEFT (both cards in positions 1–3):**
   - Swap the two cards with the **first two cards in the right half (positions 4–6)**.
   - Example: In H02, pressing K2 (Red) with both Reds in the left half swaps them with the first two cards in the right half (G37, B8).

2. **BOTH_RIGHT (both cards in positions 4–6):**
   - Swap the two cards with the **first two cards in the left half (positions 1–3)**.
   - Example: In H01, pressing K2 (Red) with both Reds in the right half swaps one Red with the first card in the left half (B6).

3. **SPLIT (one card in left, one in right):**
   - Swap the **left card with the first card in the right half** and the **right card with the first card in the left half**.
   - Example: In H03, pressing K2 (Red) with split positions swaps the left Red (position 1) with the first card in the right half (G93) and the right Red (position 4) with the first card in the left half (R88).

### Applicability
- **Key Assignments:** K1 (Blue), K2 (Red), K3 (Green).
- **Unresolved Cases:** Split scenarios may have edge cases where the first cards in the opposite half are also of the same color, but the rule remains consistent with the observed trajectories.

### Evidence
- **Successful Trajectories:** H02, H03, H11, H13, H17, H18, H19, H20 demonstrate consistent application of the rule.
- **Counterexamples:** H01, H05, H07, H09, H10, H12, H14, H15, H16 show the rule holds despite varying initial configurations.

### Notes
- **Unchanged Queues:** A press that leaves the queue unchanged still costs one action (e.g., H04, H06).
- **Terminal Reward:** Achieved when the queue matches the goal state within the budget (e.g., H02, H03, H11, H13, H17, H18, H19, H20).
```