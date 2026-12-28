---
name: state-prediction-p06-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (clicked cell is 0):**
- **Rule:** When clicked (value 0), the cell flips to 1. Its **down** and **right** neighbors are flipped if they are 1 (to 0) or 0 (to 1).  
- **Example:** Clicking E (0) flips E to 1, and its down neighbor H (1→0) and right neighbor F (0→1).  
- **Boundary Behavior:** If the cell is at the edge, only valid neighbors (e.g., down/right) are affected.  

#### **Glyph g2 (clicked cell is 0):**
- **Rule:** When clicked (value 0), the cell flips to 1. Its **down** and **left** neighbors are flipped if they are 1 (to 0) or 0 (to 1).  
- **Example:** Clicking H (0) flips H to 1, and its down neighbor (none) and left neighbor G (0→1).  
- **Boundary Behavior:** If the cell is at the edge, only valid neighbors (e.g., down/left) are affected.  

#### **Glyph g3 (clicked cell is 0):**
- **Rule:** When clicked (value 0), the cell flips to 1. Its **up** and **right** neighbors are flipped if they are 1 (to 0) or 0 (to 1).  
- **Example:** Clicking D (0) flips D to 1, and its up neighbor B (0→1) and right neighbor F (0→1).  
- **Boundary Behavior:** If the cell is at the edge, only valid neighbors (e.g., up/right) are affected.  

---

### **Supporting Evidence and Unresolved Cases**
- **Confirmed Rules:**  
  - **g1:** Flips clicked cell and down/right neighbors.  
  - **g2:** Flips clicked cell and down/left neighbors.  
  - **g3:** Flips clicked cell and up/right neighbors.  
- **Unresolved Cases:**  
  - The rule for g2 when clicked is 0 may involve additional neighbors (e.g., G and H in step 3), but the stencil logic is unclear.  
  - The effect of clicking a glyph when the cell is 1 (not 0) is not fully observed in the trajectory, so rules for 1 are not inferred.  

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1/g2/g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule for the glyph** based on the cell's value:  
   - **g1 (0):** Flip cell, down, and right neighbors.  
   - **g2 (0):** Flip cell, down, and left neighbors.  
   - **g3 (0):** Flip cell, up, and right neighbors.  
4. **Clip at boundaries** and apply changes simultaneously using the original board state.  

**Note:** Rules for glyphs when the clicked cell is 1 are not determined from the provided trajectory.
