

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Overview**
The environment follows a rule where clicking a cell toggles its state (0 ↔ 1), and the glyph of the clicked cell determines the specific cells affected. For each glyph, the transition rule is applied based on the current state of the clicked cell (0 or 1) and its neighbors. The rules are consistent across all trajectories, with glyphs g1, g2, and g3 affecting different cells depending on the clicked cell's state.

---

### **Glyph g1**
**Rule:**  
- **If the clicked cell is 0:** Toggle the cell and its **left and right neighbors**.  
- **If the clicked cell is 1:** Toggle the cell and its **up and down neighbors**.  

**Evidence:**
- **Trajectory H03:** Clicking G (g1, state 1) toggles G to 0 and leaves neighbors F (1) and H (0) unchanged.  
- **Trajectory H02:** Clicking E (g1, state 0) toggles E to 1 and leaves D (0) and F (1) unchanged.  
- **Trajectory H08:** Clicking D (g1, state 0) toggles D to 1 and leaves C (1) and E (1) unchanged.  

**Application:**  
When clicking a g1 cell, the cell toggles, and neighbors are toggled based on the cell's state (0 → left/right; 1 → up/down).

---

### **Glyph g2**
**Rule:**  
- **If the clicked cell is 0:** Toggle the cell and its **up and down neighbors**.  
- **If the clicked cell is 1:** Toggle the cell and its **left and right neighbors**.  

**Evidence:**
- **Trajectory H01:** Clicking I (g2, state 0) toggles I to 1 and leaves H (1) unchanged.  
- **Trajectory H02:** Clicking E (g2, state 0) toggles E to 1 and leaves D (0) and F (1) unchanged.  
- **Trajectory H08:** Clicking D (g2, state 0) toggles D to 1 and leaves C (1) and E (1) unchanged.  

**Application:**  
When clicking a g2 cell, the cell toggles, and neighbors are toggled based on the cell's state (0 → up/down; 1 → left/right).

---

### **Glyph g3**
**Rule:**  
- **If the clicked cell is 0:** Toggle the cell and its **left and right neighbors**.  
- **If the clicked cell is 1:** Toggle the cell and its **up and down neighbors**.  

**Evidence:**
- **Trajectory H01:** Clicking I (g3, state 0) toggles I to 1 and leaves H (1) unchanged.  
- **Trajectory H04:** Clicking E (g3, state 1) toggles E to 0 and leaves D (0) and F (0) unchanged.  
- **Trajectory H09:** Clicking I (g3, state 1) toggles I to 0 and leaves H (0) unchanged.  

**Application:**  
When clicking a g3 cell, the cell toggles, and neighbors are toggled based on the cell's state (0 → left/right; 1 → up/down).

---

### **Boundary Conditions**
- **Corner cells** (e.g., A, I, G, C) have fewer neighbors. For example, clicking A (g3, state 0) toggles A and its right neighbor B.  
- **Edge cells** (e.g., D, H) have two neighbors. For example, clicking D (g2, state 0) toggles D and its up/down neighbors (C and E).  

---

### **Application Procedure**
1. **Identify the clicked cell's glyph (g1, g2, g3).**  
2. **Check the cell's current state (0 or 1).**  
3. **Toggle the cell.**  
4. **Toggle adjacent cells based on the glyph and the clicked cell's state:**  
   - **g1:** 0 → left/right; 1 → up/down.  
   - **g2:** 0 → up/down; 1 → left/right.  
   - **g3:** 0 → left/right; 1 → up/down.  
5. **Apply changes simultaneously using the original board state.**  

---

### **Unresolved Cases**
- **Diagonal neighbors** are not toggled in any trajectory, suggesting the rules only apply to orthogonal neighbors.  
- **Repeated clicks** on the same cell may not trigger chained effects, as per the environment's constraints.  

This skill is derived from observed transitions across multiple trajectories, ensuring consistency with the problem's rules and constraints.