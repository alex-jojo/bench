

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## **g1 Rule**
- **Condition**: Clicking a g1 cell.
- **Effect**: 
  - If the cell is **0**, toggle **itself** and the **cell below** (e.g., F toggles I).
  - If the cell is **1**, toggle **itself** only.
- **Supporting Evidence**:
  - **H07**: Clicking F (g1, 0) toggles F and I.
  - **H11**: Clicking B (g1, 1) toggles B only.
  - **H19**: Clicking F (g1, 0) toggles F and I.

## **g2 Rule**
- **Condition**: Clicking a g2 cell.
- **Effect**: Always toggle **itself** regardless of its state.
- **Supporting Evidence**:
  - **H03**: Clicking A (g2, 1) toggles A.
  - **H05**: Clicking C (g2, 0) toggles C.
  - **H08**: Clicking G (g2, 1) toggles G.

## **g3 Rule**
- **Condition**: Clicking a g3 cell.
- **Effect**: 
  - If the cell is **1**, toggle **itself** and the **cell to the right** (e.g., E toggles F).
  - If the cell is **0**, toggle **itself** only.
- **Supporting Evidence**:
  - **H01**: Clicking E (g3, 1) toggles E and F.
  - **H02**: Clicking I (g3, 0) toggles I.
  - **H06**: Clicking D (g3, 0) toggles D (but not adjacent cells; this may be an exception or boundary case).

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's state** before clicking (0 or 1).
3. **Apply the rule**:
   - **g1**: Toggle itself (if 1) or itself + cell below (if 0).
   - **g2**: Toggle itself.
   - **g3**: Toggle itself + cell to the right (if 1) or itself (if 0).
4. **Simultaneously update all affected cells** using the original board state.
5. **Clip at boundaries** (e.g., no cell to the left of A or right of I).

## **Unresolved Cases**
- **g3 Rule Ambiguity**: In **H06**, clicking D (g3, 0) toggles D and E, which contradicts the rule of toggling only itself when 0. This may indicate an exception for edge cells or a need for further data.