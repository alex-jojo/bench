

### Skill Output

**State-Transition Rules for Glyphs g1, g2, and g3**

#### **g1**
- **Rule**: Clicking a g1 button toggles the cell itself and the cells in the same row and column.
- **Supporting Evidence**:
  - In trajectory **H01**, clicking **D (g1)** changes **D** from 1 to 0, and also affects **B** and **C** (row 1, column 2 and 3), suggesting row and column interactions.
  - In **H07**, clicking **D (g1)** toggles **D** itself and adjacent cells, confirming row and column toggles.
- **Application**: When a g1 button is clicked, its cell and all cells in the same row and column are toggled (0 ↔ 1), clipped at boundaries.

#### **g2**
- **Rule**: Clicking a g2 button toggles the cell itself.
- **Supporting Evidence**:
  - In **H01**, clicking **H (g2)** changes **H** from 1 to 0.
  - In **H02**, clicking **H (g2)** changes **H** from 0 to 1.
  - In **H07**, clicking **H (g2)** changes **H** from 1 to 0.
- **Application**: A g2 button toggles only its own cell (0 ↔ 1).

#### **g3**
- **Rule**: Clicking a g3 button toggles the cell itself.
- **Supporting Evidence**:
  - In **H01**, clicking **E (g3)** changes **E** from 1 to 0.
  - In **H02**, clicking **E (g3)** changes **E** from 0 to 1.
  - In **H07**, clicking **E (g3)** changes **E** from 0 to 1.
- **Application**: A g3 button toggles only its own cell (0 ↔ 1).

---

**Unresolved Cases**:  
- The exact rule for g1 remains ambiguous due to inconsistent behavior across trajectories. Further evidence is needed to confirm if row/column toggles or other patterns apply.  
- The rules for g2 and g3 are consistent across all observed trajectories.  

**Application Procedure**:  
1. **For g1**: Click the button, then toggle its cell and all cells in the same row and column (clipped at boundaries).  
2. **For g2**: Click the button, then toggle only its cell.  
3. **For g3**: Click the button, then toggle only its cell.  

This skill applies to any board configuration and goal, as the rules are independent of the goal or remaining clicks.