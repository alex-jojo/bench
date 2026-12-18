# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1 in the P05 benchmark, applying the defined transition rules.

## Possible Strategies
1. Identify the clicked cell (D) and its glyph (g3)
2. Confirm the original value of the clicked cell (1)
3. Apply g3 transition rules: flip the cell and its right neighbor (E)
4. Maintain all other cells unchanged
5. Generate the updated board state

## Retrieved Lessons
- Apply glyph-specific transition rules considering clicked cell value and neighbor interactions
- Handle boundary conditions by ignoring out-of-bound neighbors
- Use original board state for simultaneous updates

## Execution Checklist
- Verify clicked cell is D with glyph g3 and value 1
- Flip cell D (1 → 0)
- Flip right neighbor E (0 → 1)
- Keep all other cells (A, B, C, F, G, H, I) unchanged
- Combine results into new state string: 100010001

## Cautions
- Ensure no chained effects or intermediate rewards are considered
- Confirm right neighbor exists (E is valid for D)
- Use original board state for all calculations
Current observations and environment feedback always override this skill.