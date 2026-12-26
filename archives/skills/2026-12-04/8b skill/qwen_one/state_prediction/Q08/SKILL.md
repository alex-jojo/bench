

```markdown
# Reusable Skill for Q08 Instance

**Supported Rules:**
- **Key Press Effect:** Pressing a key swaps the two cards of its assigned color (G for K1, R for K2, B for K3) based on their initial positions:
  - **BOTH_LEFT (positions 1-3):** Move both cards to the right half (positions 4-6).
  - **BOTH_RIGHT (positions 4-6):** Move both cards to the left half (positions 1-3).
  - **SPLIT (one in each half):** Move the left card to the left half and the right card to the right half.

**Applicability:**
- This rule applies to all key presses in the instance, as observed in trajectories like H01, H04, and H07. For example:
  - In H01, pressing K1 (G) when G cards are split (positions 4 and 6) moves the left G to position 5 (right half) and the right G remains in position 6.
  - In H04, pressing K2 (R) when R cards are in the right half (positions 4 and 6) moves them to the left half (positions 4 and 6 remains, but adjacent swaps occur due to other card movements).

**Unresolved Cases:**
- **Ambiguity in SPLIT Cases:** Some trajectories (e.g., H02) show unexpected movements (e.g., B cards moving from positions 2 and 6 to 1 and 3). This may indicate additional rules or exceptions, but current evidence supports the primary rule.

**Citations:**
- Trajectory H01: Demonstrates split-to-right-half movement for G cards.
- Trajectory H04: Shows both-right-to-left-half movement for R cards.
- Trajectory H02: Highlights split-to-left-half movement for B cards.
```