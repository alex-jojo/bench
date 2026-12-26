

```markdown
# Skill: Color-Specific Rearrangement Based on Position Cases

**Supported Rules:**
1. **BOTH_LEFT (Color Cards in Positions 1-3):** Press the key to move both cards to the right half (positions 4-6).
2. **BOTH_RIGHT (Color Cards in Positions 4-6):** Press the key to move both cards to the left half (positions 1-3).
3. **SPLIT (One Card in Left, One in Right):** Press the key to swap the two cards across the split (e.g., left card moves to right, right to left).

**Applicability:**
- **K1 (Red):** Apply rule 1 if both R cards are in 1-3; rule 2 if in 4-6; rule 3 if split.
- **K2 (Blue):** Same as K1.
- **K3 (Green):** Same as K1.

**Unresolved Cases:**
- **Ambiguity in SPLIT Action:** In some trajectories (e.g., H02), pressing K2 (Blue) moves one card to the right while the other remains in the right half. This may require further observation to confirm if the SPLIT rule involves partial movement or full swap.

**Example Trajectories:**
- **H01 (Split R):** Pressing K1 (R) moves both R cards to the left half.
- **H03 (BOTH_RIGHT R):** Pressing K1 (R) moves R cards to the left half.
- **H02 (Split B):** Pressing K2 (B) moves one B card to the right half.

**Note:** This skill assumes consistent behavior for each key and case, as per the problem constraints. Adjustments may be needed if counterexamples arise.
```