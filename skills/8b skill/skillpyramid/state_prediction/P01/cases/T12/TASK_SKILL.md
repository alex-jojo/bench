# Predict Board State After G3 Click

## Purpose
Calculates the next board state after clicking a g3 glyph button using original values and glyph-specific rules. This skill handles the base toggle operation and g3's left neighbor rule when the clicked cell was originally 1.

## Possible Strategies
1. **Identify the clicked cell** (button C, glyph g3)
2. **Verify original value** (confirmed as 1)
3. **Apply base toggle** to the clicked cell (C)
4. **Toggle left neighbor** (B) due to g3 rule for original value 1
5. **Preserve all other cells**

## Retrieved Lessons
- **Base Toggle**: Use toggle-clicked-cell for fundamental value flip (0↔1)
- **g3 Neighbor Rule**: When original value is 1, toggle left neighbor (B) in addition to self
- **Boundary Handling**: Ensure left neighbor exists (column 3 has valid left neighbor B)

## Execution Checklist
- **Confirm glyph**: Button C has glyph g3
- **Verify original value**: Board before click shows C=1
- **Apply base toggle**: C (1) → 0
- **Toggle left neighbor**: B (1) → 0
- **Preserve others**: A, D-I remain unchanged
- **Final state**: 000001111

## Cautions
- **Use original values**: All calculations must use pre-click state
- **Simultaneous updates**: Changes to C and B happen at the same time
- **Boundary check**: No left neighbor for column 1 cells
- **No chaining**: Only direct effects from the click are applied

Current observations and environment feedback always override this skill.