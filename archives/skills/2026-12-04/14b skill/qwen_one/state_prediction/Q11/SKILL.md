

### Skill: Key Press Rearrangement Rules

**Key Behavior Rules:**
- **K2 (G color)**: When the two G cards are in the **right half** (positions 4-6), pressing **K2** rotates the **left half** (positions 1-3) **left by one** and the **right half** (positions 4-6) **right by one**.  
  - Example: In *H01*, G cards at positions 4-5 → after pressing K2, the left half becomes [B64, B58, G80], and the right half becomes [G13, R5, R89].

- **K1 (R color)**: When the two R cards are in the **right half** (positions 4-6), pressing **K1** applies the same rotation rule as K2.  
  - Example: In *H06*, R cards at positions 4-5 → after pressing K1, the left half becomes [G15, R40, B55], and the right half becomes [R80, B51, G53].

- **K3 (B color)**: When the two B cards are in the **right half** (positions 4-6), pressing **K3** applies the same rotation rule.  
  - Example: In *H08*, B cards at positions 1 and 5 (split case not applicable here; see below for split rules).

**Unresolved Cases:**
- **BOTH_LEFT**: No clear rule derived from the data. For example, in *H08* (K1 pressed with R cards in positions 2-3), the queue did not change, suggesting possible inaction or a different rule.
- **SPLIT**: Inconsistent behavior observed. For example, in *H01* (K1 pressed with R cards split), the left R moved to position 2, while in *H06* (K1 pressed with R cards split), the left R moved to position 1. Further data is needed to generalize.

**Application:**
- Always check the positions of the two cards of the key's color before pressing.
- Apply the **rotation rule** for **BOTH_RIGHT** cases.
- For **BOTH_LEFT** or **SPLIT**, use caution and verify against specific examples.  

**Trajectory Examples:**
- *H01* (K2, BOTH_RIGHT): Confirms rotation rule for G cards.
- *H06* (K1, BOTH_RIGHT): Confirms rotation rule for R cards.
- *H08* (K1, BOTH_LEFT): No change observed, suggesting potential inaction or alternative rule.  

**Note:** The rotation rule is consistent for keys when their color cards are in the right half, but further exploration is needed for other cases.