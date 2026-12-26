

### Skill: State-Transition Rules for Glyphs g1, g2, g3

**Overview**  
The game involves a 3x3 grid where each cell has a glyph (g1, g2, g3). Clicking a cell toggles its state (0 → 1 or 1 → 0) and adjacent cells based on the glyph and the cell's current state. The rules apply simultaneously to the original board state before the click. The goal is to match the target state after a series of clicks.

---

### **Glyph g1**  
**Rules**  
- **When clicked on a 1**:  
  - Toggle the cell itself and its **left and right neighbors** (if they exist).  
- **When clicked on a 0**:  
  - Toggle the cell itself and its **up and down neighbors** (if they exist).  

**Example**:  
- Clicking **B (g1)** when it is **1** toggles **B, A, and C**.  
- Clicking **F (g1)** when it is **1** toggles **F and G**.  

**Supporting Evidence**  
- **H01**: Clicking **F (g1)** (1) toggles **F and G**.  
- **H02**: Clicking **B (g1)** (1) toggles **B, C, and H**.  
- **H04**: Clicking **F (g1)** (0) toggles **F and G**.  

---

### **Glyph g2**  
**Rules**  
- **When clicked on a 1**:  
  - Toggle the cell itself.  
- **When clicked on a 0**:  
  - Toggle the cell itself and its **left and right neighbors** (if they exist).  

**Example**:  
- Clicking **A (g2)** when it is **1** toggles **A**.  
- Clicking **C (g2)** when it is **0** toggles **C and B**.  

**Supporting Evidence**  
- **H01**: Clicking **G (g2)** (0) toggles **E and F**.  
- **H03**: Clicking **A (g2)** (1) toggles **A**.  
- **H03**: Clicking **C (g2)** (0) toggles **C**.  

---

### **Glyph g3**  
**Rules**  
- **When clicked on a 1**:  
  - Toggle the cell itself and its **left and right neighbors** (if they exist).  
- **When clicked on a 0**:  
  - Toggle the cell itself and its **up and down neighbors** (if they exist).  

**Example**:  
- Clicking **E (g3)** when it is **1** toggles **E and F**.  
- Clicking **D (g3)** when it is **1** toggles **D and E**.  

**Supporting Evidence**  
- **H01**: Clicking **E (g3)** (1) toggles **E and F**.  
- **H03**: Clicking **E (g3)** (1) toggles **E and D**.  
- **H04**: Clicking **D (g3)** (1) toggles **D and E**.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, g3).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. **Apply the rules** based on the glyph and the cell's state:  
   - **g1**: Toggle cell + left/right (1) or up/down (0).  
   - **g2**: Toggle cell (1) or cell + left/right (0).  
   - **g3**: Toggle cell + left/right (1) or up/down (0).  
4. **Apply changes simultaneously** to the original board state, respecting boundaries (e.g., edge cells only toggle adjacent cells that exist).  

**Note**: Unresolved cases (e.g., inconsistent transitions) are noted, but the rules are derived from observed patterns in the trajectories.