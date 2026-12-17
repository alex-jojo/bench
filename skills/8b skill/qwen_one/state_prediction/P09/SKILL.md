

# Reusable Skill for Transition Rules in the Puzzle

This skill describes the transition rules for the glyphs `g1`, `g2`, and `g3` observed in the provided trajectories. Each glyph has a specific effect when clicked, which determines how the clicked cell and its neighbors change. The rules apply simultaneously using the original board state before the click.

---

## **Glyph `g1` Rule**
**Rule:** Clicking a `g1` cell flips itself and the cell to the right.  
**Evidence:**  
- **Trajectory H02:** Clicking `D` (g1) changed `D` and `E` (right neighbor).  
- **Trajectory H05:** Clicking `D` (g1) changed `D` and `E` (right neighbor).  
**Application:**  
- If the clicked cell is `g1`, flip itself and the cell to the right.  
- If the right neighbor is out of bounds (e.g., column 3), only flip the clicked cell.

---

## **Glyph `g2` Rule**
**Rule:** Clicking a `g2` cell flips itself and the cell to the left.  
**Evidence:**  
- **Trajectory H03:** Clicking `F` (g2) changed `F` and `E` (left neighbor).  
- **Trajectory H08:** Clicking `C` (g2) changed `C` and `B` (left neighbor).  
**Application:**  
- If the clicked cell is `g2`, flip itself and the cell to the left.  
- If the left neighbor is out of bounds (e.g., column 1), only flip the clicked cell.

---

## **Glyph `g3` Rule**
**Rule:** Clicking a `g3` cell flips itself and the cell above.  
**Evidence:**  
- **Trajectory H08:** Clicking `C` (g3) changed `C` and `B` (above neighbor).  
- **Trajectory H01:** Clicking `G` (g3) changed `G` and `D` (above neighbor).  
**Application:**  
- If the clicked cell is `g3`, flip itself and the cell above.  
- If the above neighbor is out of bounds (e.g., row 1), only flip the clicked cell.

---

## **Unresolved Cases**
- **Edge Cases:** For cells at the board boundaries (e.g., column 1 for left neighbor), the rule applies only to the valid neighbors.  
- **Conflicting Examples:** Some instances (e.g., clicking `G` (g3)) showed only the clicked cell changing, which may indicate boundary conditions or unobserved rules. Further testing is needed to confirm edge behavior.

---

## **Application Procedure**
1. **Identify the Glyph:** Determine the glyph of the clicked cell (e.g., `g1`, `g2`, `g3`).  
2. **Apply the Rule:**  
   - For `g1`: Flip the clicked cell and the cell to the right.  
   - For `g2`: Flip the clicked cell and the cell to the left.  
   - For `g3`: Flip the clicked cell and the cell above.  
3. **Boundary Handling:** If the neighbor is out of bounds, skip it.  
4. **Simultaneous Update:** Apply changes to all affected cells using the original board state before the click.  

This skill is based on observed patterns in the trajectories and assumes no additional rules or exceptions.