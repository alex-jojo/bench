---
name: state-prediction-p06-h15
description: |
  Skill for State-Transition Rules of Glyphs g1, g2, g3
---

```markdown
# Skill for State-Transition Rules of Glyphs g1, g2, g3

## Supported Rules
Clicking a cell with glyph **g1**, **g2**, or **g3** flips the cell's value (0 becomes 1, 1 becomes 0). Neighbors are **unchanged**. The rule applies **independently** of the cell's original value (0 or 1) and is **consistent** across all instances of the same glyph.

## Supporting Evidence
1. **g3**:
   - Clicking **D (g3)** when it was **1** flipped it to **0** (step 1).
   - Clicking **F (g3)** when it was **0** flipped it to **1** (step 2).
   - Clicking **D (g3)** again when it was **0** flipped it to **1** (step 5).
   - Neighbors of **D** and **F** remained unchanged in all cases.

2. **g1**:
   - Clicking **E (g1)** when it was **0** flipped it to **1** (step 3).
   - Clicking **I (g1)** when it was **0** flipped it to **1** (step 6).
   - Neighbors of **E** and **I** remained unchanged.

3. **g2**:
   - Clicking **A (g2)** when it was **1** flipped it to **0** (step 4).
   - Clicking **A (g2)** again when it was **0** flipped it to **1** (step 7).
   - Neighbors of **A** remained unchanged.

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Flip the clicked cell's value** (0 → 1, 1 → 0).
3. **Leave all neighbors unchanged** (no modifications to adjacent cells).
4. **Apply the rule simultaneously** using the original board state before the click.

## Unresolved Cases
- The problem states that the same glyph may have different effects based on the clicked cell's state, but in this instance, all glyphs behave uniformly (flipping the cell without affecting neighbors). This suggests that the environment's rules for these glyphs are consistent, though other scenarios may vary.
- No evidence directly supports or rules out boundary effects (e.g., edge cells with no neighbors), as no such cases were observed in the trajectory.
```
