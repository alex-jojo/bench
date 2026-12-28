---
name: glyph-driven-state-transition-management
description: |
  High-level abstraction of glyph-based state transition logic
---

### **Purpose**  
Coordinates glyph-specific state transitions by applying glyph-driven rules to clicked cells, ensuring consistent behavior across all glyphs and board configurations.  

### **When to Use**  
- For tasks requiring dynamic state updates based on glyph type (g1/g2/g3).  
- When the goal depends on precise cell interactions, including neighbor effects.  

### **Inputs / Expected Context**  
- A 3x3 grid of cells with glyphs (g1/g2/g3).  
- The current state of each cell (0 or 1).  
- The clicked cell’s glyph and original value (0 or 1).  

### **Workflow**  
1. **Identify the glyph** of the clicked cell (g1/g2/g3).  
2. **Check the clicked cell’s value** (0 or 1) before the click.  
3. **Apply glyph-specific rules**:  
   - **g1**: Flip the cell and update right/down neighbors based on their original values.  
   - **g2**: Flip the cell and update left/up neighbors based on their original values.  
   - **g3**: Flip the cell independently of neighbors.  
4. **Simultaneously apply changes** using the original board state.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

### **Verification**  
- Confirm the final board matches the goal state (terminal reward = 1).  
- Validate that all glyph-specific rules are applied consistently.  

### **Constraints / Guardrails**  
- Glyph rules are applied **independently** of other glyphs.  
- Neighbor effects depend on the **original state** of affected cells.  
- No chained clicks or delayed updates.  

### **Output**  
A 3x3 board state where glyph-driven transitions have been applied, with terminal reward 1 if the goal is matched.
