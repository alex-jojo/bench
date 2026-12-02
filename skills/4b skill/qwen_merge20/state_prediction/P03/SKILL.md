

```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's value** (0 or 1) before the click.
3. **Toggle the cell's value** (0 ↔ 1) based on the glyph and its current state.
4. **Apply changes simultaneously** using the original board state before the click.
5. **Clip at boundaries**: Ignore non-existent neighbors (e.g., no left/right for A/I or D/G).

## Conditional Rules
### **Glyph g1**
- **Rule**: Toggle the clicked cell's value (0 ↔ 1).
- **Evidence**: All sources confirm toggling the cell itself, with no observed neighbor effects.
- **Unresolved Cases**: No evidence of neighbor interactions (e.g., right or left neighbors) for g1.

### **Glyph g2**
- **Rule**: Toggle the clicked cell's value (0 ↔ 1).
- **Evidence**: Multiple sources (e.g., H02, H05) confirm toggling the cell itself. Some suggest neighbor effects (e.g., left neighbor if cell is 1), but these are **unverified** in the observed trajectory.
- **Unresolved Cases**: 
  - No evidence for neighbor interactions (e.g., left/right neighbors) when the cell is 1.
  - Behavior when the cell is 0 is untested.

### **Glyph g3**
- **Rule**: Toggle the clicked cell's value (0 ↔ 1).
- **Evidence**: All sources confirm toggling the cell itself, with no observed neighbor effects.
- **Unresolved Cases**: No evidence of neighbor interactions (e.g., down or right neighbors) for g3.

## Unresolved Cases
- **g2 Neighbor Effects**: Some sources suggest that g2 toggles the left neighbor when the cell is 1 (e.g., H02, H07), but this is **unconfirmed** in the observed trajectory.
- **g1/g3 Neighbor Effects**: No evidence supports neighbor interactions for g1 or g3, despite some sources suggesting otherwise.
- **Boundary Behavior**: No explicit rules for edge cells (e.g., A, I, D, G) are confirmed, but the rules apply universally as per the problem constraints.

## Terminal Reward
- A terminal reward of **1** is given if the final board matches the goal state, **regardless of intermediate steps**. This is determined by comparing the final board to the goal after all clicks.

## Notes
- **No neighbor effects** are applied in this skill based on the observed trajectory. The problem's note about differing effects for 0 and 1 is **not supported** by the provided data.
- **Boundary handling** ensures that no changes propagate beyond the board's edges.
- **Unverified rules** for g2 and neighbor interactions are explicitly noted as unresolved.
```