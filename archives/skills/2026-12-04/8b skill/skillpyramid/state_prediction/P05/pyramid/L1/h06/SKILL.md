---
name: state-prediction-p05-h06
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3 with g2 toggling via shared skill
---

### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**:  
- **If the clicked cell is 0**: Toggle **itself**.  
- **If the clicked cell is 1**: Toggle **itself and the cell below**.  

**Evidence**:  
- **Step 2 (click B, g1)**: B was 1 → toggled itself (B→0) and the cell below (E→1).  
- **Step 4 (click H, g1)**: H was 0 → toggled itself (H→1).  

**Application**:  
- Clicking a g1 cell toggles itself. If the cell was 1, it also toggles the cell directly below.  

---

#### **Glyph g2**  
**Rule**:  
[reuse skill: state-prediction-p05-g2-toggle | when: clicked g2 cell (A, C, G) | provides: toggle g2 cell regardless of state]  
- **Effect**: Toggles the clicked g2 cell's state (0 ↔ 1) without affecting other cells.  

**Application**:  
- Clicking a g2 cell (A, C, G) triggers the g2-toggle skill to flip its state.  

---

#### **Glyph g3**  
**Rule**:  
- **If the clicked cell is 0**: Toggle **itself and the cell to the right**.  
- **If the clicked cell is 1**: Toggle **itself**.  

**Evidence**:  
- **Step 1 (click D, g3)**: D was 0 → toggled itself (D→1) and the cell to the right (E→0).  
- **Step 3 (click I, g3)**: I was 1 → toggled itself (I→0).  

**Application**:  
- Clicking a g3 cell toggles itself. If the cell was 0, it also toggles the cell to the right.  

---

### **Boundary Handling**  
- **Edge cells**: Neighbors outside the board are ignored (e.g., clicking a corner cell toggles only valid neighbors).  
- **Example**: Clicking G (row 3, column 1) toggles itself and the cell to the right (H), but not the cell below (no such cell).  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its state (0 or 1)** before the click.  
3. **Apply the rule** for the glyph and state:  
   - For g1: Toggle itself (if 0) or itself + below (if 1).  
   - For g2: [reuse skill: state-prediction-p05-g2-toggle]  
   - For g3: Toggle itself (if 1) or itself + right (if 0).  
4. **Simultaneously update all affected cells** using the original board state.  

This skill is derived from the observed trajectory H06 and applies to the instance P05.
