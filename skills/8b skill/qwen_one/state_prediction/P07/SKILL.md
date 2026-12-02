

# Reusable Skill for Board Transition Rules

## Glyph-Specific Transition Rules

### **g1 Rule**
- **Condition**: When the clicked cell is **0**, toggle **itself** and **adjacent cells** (up, down, left, right).
- **Condition**: When the clicked cell is **1**, toggle **itself** only.
- **Evidence**: 
  - **H01**: Clicking `I` (g1, 1) toggles itself (1→0). 
  - **H02**: Clicking `A` (g1, 1) toggles itself (1→0), then clicking again (0→1). 
  - **H06**: Clicking `E` (g1, 1) toggles itself (1→0). 

### **g2 Rule**
- **Condition**: When the clicked cell is **0**, toggle **itself** and **adjacent cells**.
- **Condition**: When the clicked cell is **1**, toggle **adjacent cells** only.
- **Evidence**: 
  - **H02**: Clicking `H` (g2, 0) toggles itself (0→1) and neighbors (G, I). 
  - **H04**: Clicking `C` (g2, 0) toggles itself (0→1) and neighbors (B, D, F). 
  - **H07**: Clicking `F` (g2, 0) toggles itself (0→1) and neighbors (E, G, I). 

### **g3 Rule**
- **Condition**: When the clicked cell is **0**, toggle **itself** and **adjacent cells**.
- **Condition**: When the clicked cell is **1**, toggle **itself** only.
- **Evidence**: 
  - **H04**: Clicking `B` (g3, 1) toggles itself (1→0). 
  - **H07**: Clicking `B` (g3, 0) toggles itself (0→1) and neighbors (A, C, E). 
  - **H09**: Clicking `F` (g3, 0) toggles itself (0→1) and neighbors (E, G, I). 

## Application Procedure

1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** (0 or 1) **before** the click.
3. **Apply the rule**:
   - **For g1**: 
     - If 0 → toggle itself and adjacent cells.
     - If 1 → toggle itself only.
   - **For g2**: 
     - If 0 → toggle itself and adjacent cells.
     - If 1 → toggle adjacent cells only.
   - **For g3**: 
     - If 0 → toggle itself and adjacent cells.
     - If 1 → toggle itself only.
4. **Simultaneously update all cells** using the original board state before the click.
5. **Clip at boundaries** (no changes for out-of-bounds neighbors).

## Unresolved Cases
- **Boundary effects**: The rules assume standard adjacency (up, down, left, right). Edge cells have fewer neighbors (e.g., corner cells have 2 neighbors).
- **Ambiguity in g2**: Some steps (e.g., H02) show mixed behavior, but the majority of evidence supports the described rule.