

```markdown
# Reusable Skill for Q02 Instance

**Supported Rules:**
1. **BOTH_LEFT (Color in Left Half):** Press the key corresponding to the color. This swaps the two cards of the color with the first two cards in the right half (positions 4-6).  
   - *Example:* In trajectory H02, pressing **K2 (Green)** when both green cards are in the left (positions 1 and 2) swaps them with the first two right-half cards (B24 and R43), moving green cards to positions 1 and 6.  
   - *Example:* In trajectory H03, pressing **K3 (Red)** when both red cards are in the left (positions 1 and 3) swaps them with the first two right-half cards (B65 and G98), moving red cards to positions 1 and 2.

2. **BOTH_RIGHT (Color in Right Half):** Press the key corresponding to the color. This swaps the two cards of the color with the first two cards in the left half (positions 1-3).  
   - *Example:* In trajectory H01, pressing **K1 (Blue)** when both blue cards are in the left (positions 1 and 3) swaps them with the first two right-half cards (G68 and R44), but the observed result shows a different pattern, indicating possible ambiguity.

3. **SPLIT (Color in Both Halves):** Press the key corresponding to the color. This swaps the two cards of the color with each other.  
   - *Example:* In trajectory H03, pressing **K3 (Red)** when both red cards are in the left (positions 1 and 3) results in them being swapped to positions 1 and 2, suggesting a swap with adjacent cards.

**Applicability:**
- **BOTH_LEFT/BOTH_RIGHT:** Use when the two cards of the color are in the same half.  
- **SPLIT:** Use when the two cards of the color are in different halves.

**Unresolved Cases:**
- In trajectory H01, pressing **K1 (Blue)** when both cards are in the left does not clearly align with the observed swap pattern, suggesting potential ambiguity in the rule for BOTH_LEFT.  
- Trajectory H02's initial steps show inconsistent results, possibly due to overlapping swaps with other cards.

**Notes:**
- Always verify the positions of the two cards of the color before pressing the key.  
- The same key and case use consistent rules, but exceptions may exist in complex scenarios.  
- Use the skill to iteratively move cards toward the goal, adjusting based on observed outcomes.
```