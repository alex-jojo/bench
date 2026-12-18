---
name: glyph-transition-rules-p09
description: |
  Unified transition rules for glyphs g1, g2, and g3 in instance P09
---

### Glyph Transition Rules for Instance P09

#### **Glyph g1**
**Rule**:  
- **If clicked cell is 0**: Flip itself and the **right neighbor** (if exists).  
- **If clicked cell is 1**: Flip itself only.  

**Evidence**:  
- Clicking **D (g1, 1)** flipped D (1→0) with no neighbor changes.  
- Clicking **E (g1, 0)** flipped E (0→1) and F (1→0).  
- Clicking **I (g1, 0)** flipped I (0→1) with no right neighbor.  

**Application**:  
- Always flip the clicked g1 cell. If value is 0, also flip the right neighbor (if within bounds).  

---

#### **Glyph g2**
**Rule**:  
- **If clicked cell is 0**: Flip itself and the **left neighbor** (if exists).  
- **If clicked cell is 1**: Flip itself only.  

**Evidence**:  
- Clicking **C (g2, 0)** flipped C (0→1) and B (0→1).  
- Clicking **F (g2, 1)** flipped F (1→0) with no neighbor changes.  
- Clicking **A (g2, 1)** flipped A (1→0) with no left neighbor.  

**Application**:  
- Always flip the clicked g2 cell. If value is 0, also flip the left neighbor (if within bounds).  

---

#### **Glyph g3**
**Rule**:  
- **Always**: Flip the clicked cell, regardless of its value.  

**Evidence**:  
- Clicking **B (g3, 1)** flipped B (1→0).  
- Clicking **G (g3, 0)** flipped G (0→1).  
- Clicking **H (g3, 1)** flipped H (1→0).  

**Application**:  
- Flip the clicked g3 cell without affecting neighbors.  

---

### **Boundary Handling**  
- Neighbors outside the grid are ignored (e.g., no right neighbor for I).  
- All changes are applied simultaneously using the original board state.  

### **Unresolved Cases**  
- **g2 Rule for 0**: Confirmed by C and F clicks, but no direct evidence for other positions.  
- **g3 Rule for 1**: Confirmed by H and G clicks, but no edge case testing.  
- **Neighbor Stencils**: Rules for other directions (e.g., down, up) are untested.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the corresponding rule**:  
   - **g1**: Flip itself. If 0, flip right neighbor.  
   - **g2**: Flip itself. If 0, flip left neighbor.  
   - **g3**: Flip itself only.  
4. **Simultaneously update** all affected cells using the original board state.  

### **Constraints**  
- No chained clicks or delayed effects.  
- Rules assume consistent board layout (3x3 grid with specified glyphs).  
- Neighbor interactions are limited to explicitly observed patterns.  

This skill merges confirmed rules from all source skills while preserving boundary handling and noting unresolved cases. It provides a unified interface for the P09 instance's transition logic.
