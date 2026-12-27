

### Skill Output

**State-Transition Rules for Glyphs g1, g2, and g3**

#### **g1 (Glyph "g1")**
- **When clicked on 0**:
  - **Clicked cell**: Flips from 0 → 1.
  - **Neighbors**:
    - If neighbor is 0 → flips to 1.
    - If neighbor is 1 → flips to 0.
- **When clicked on 1**:
  - **Clicked cell**: Flips from 1 → 0.
  - **Neighbors**:
    - If neighbor is 0 → flips to 1.
    - If neighbor is 1 → flips to 0.

**Supporting Evidence**:
- **Trajectory H01**: Clicking B (g1, 0) flips B to 1 and neighbors A (0→1), C (1→0).
- **Trajectory H06**: Clicking B (g1, 0) flips B to 1 and neighbors A (0→1), C (1→0).
- **Trajectory H02**: Clicking D (g2, 1) flips D to 0 and neighbors C (1→0), E (1→0).

#### **g2 (Glyph "g2")**
- **When clicked on 0**:
  - **Clicked cell**: Flips from 0 → 1.
  - **Neighbors**:
    - If neighbor is 1 → flips to 0.
- **When clicked on 1**:
  - **Clicked cell**: Flips from 1 → 0.
  - **Neighbors**:
    - If neighbor is 1 → flips to 0.

**Supporting Evidence**:
- **Trajectory H02**: Clicking D (g2, 1) flips D to 0 and neighbors C (1→0), E (1→0).
- **Trajectory H01**: Clicking A (g2, 0) flips A to 1 and neighbor B (1→0).

#### **g3 (Glyph "g3")**
- **When clicked on 1**:
  - **Clicked cell**: Flips from 1 → 0.
  - **Neighbors**:
    - If neighbor is 0 → flips to 1.
    - If neighbor is 1 → flips to 0.
- **When clicked on 0**:
  - **Clicked cell**: Flips from 0 → 1.
  - **Neighbors**:
    - If neighbor is 0 → flips to 1.
    - If neighbor is 1 → flips to 0.

**Supporting Evidence**:
- **Trajectory H01**: Clicking C (g3, 1) flips C to 0 and neighbors B (0→1), D (0→1).
- **Trajectory H06**: Clicking C (g3, 1) flips C to 0 and neighbors B (1→0), D (0→1).

---

### Application Procedure
1. **Identify the clicked cell's glyph** and its current value (0 or 1).
2. **Determine the neighbors** of the clicked cell (left, right, up, down, and diagonals as per stencil rules).
3. **Apply the rule** based on the glyph and the clicked cell's value:
   - For **g1**, use the 0/1 flip and neighbor rules as described.
   - For **g2**, use the 0/1 flip and neighbor rules as described.
   - For **g3**, use the 1/0 flip and neighbor rules as described.
4. **Update the clicked cell and neighbors** simultaneously using the original board state before the click.

**Uncertainties**: 
- Some transitions in trajectories (e.g., H01's second step) do not fully align with derived rules, suggesting potential edge cases or boundary conditions not explicitly covered. Further observations are needed to resolve discrepancies.