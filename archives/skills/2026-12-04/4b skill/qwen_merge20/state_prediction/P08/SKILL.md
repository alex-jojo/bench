

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## **Overview**  
This skill defines the rules for interacting with glyphs `g1`, `g2`, and `g3` on a 3x3 grid. All glyphs toggle the state of the clicked cell (0 ↔ 1) **regardless of its initial value**. No neighboring cells are modified in the observed trajectory, and boundary effects are not confirmed. The rules apply independently of the goal or remaining clicks.

---

## **Rules for Glyphs**  
### **Glyph g1**  
- **Rule**: Clicking a `g1` cell toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **E (g1, 1)** → becomes 0.  
  - Clicking **I (g1, 0)** → becomes 1.  
  - Clicking **B (g1, 0)** → becomes 1.  
- **Application**: Toggle the clicked cell. No neighbor effects observed.  

### **Glyph g2**  
- **Rule**: Clicking a `g2` cell toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **C (g2, 0)** → becomes 1.  
  - Clicking **G (g2, 1)** → becomes 0.  
  - Clicking **D (g2, 0)** → becomes 1.  
- **Application**: Toggle the clicked cell. No neighbor effects observed.  

### **Glyph g3**  
- **Rule**: Clicking a `g3` cell toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **F (g3, 1)** → becomes 0.  
  - Clicking **A (g3, 1)** → becomes 0.  
  - Clicking **H (g3, 0)** → becomes 1.  
- **Application**: Toggle the clicked cell. No neighbor effects observed.  

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Toggle the cell's value**:  
   - If the cell is `0`, it becomes `1`.  
   - If the cell is `1`, it becomes `0`.  
4. **Apply changes simultaneously** using the original board state (no chaining).  
5. **Clip at boundaries**: If the cell is at the edge (e.g., `A`, `I`, `G`, `H`), only the clicked cell is toggled.  

---

## **Unresolved Cases**  
- **g3**: No evidence of neighbor interactions in the trajectory. The rule is inferred to be the same as g1/g2.  
- **Boundary Behavior**: No data confirms how glyphs behave at the edges (e.g., `A`, `I`).  
- **Neighbor Effects**: The problem states that same-glyph clicks on 0 and 1 may affect neighbors differently, but **no evidence** in the trajectory supports this.  

---

## **Terminal Reward**  
- A recorded attempt earns **1** if the final state matches the goal (**000000111**) and **0** otherwise.  
- The rules apply **independently of the goal**.  

---

## **Notes**  
- This skill is grounded in the observed transitions in the trajectory (H01, H02, H03, H05, H07, H11, H13, H15, H16, H17, H18, H19, H20).  
- **g3** behavior is confirmed to follow the same toggle rule as g1 and g2, with no evidence of neighbor effects.  
- **Boundary conditions** and **neighbor interactions** remain unverified and are not supported by the trajectory.