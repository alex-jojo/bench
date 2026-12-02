

# Reusable Skill for Grid Transitions

## Glyph Transition Rules

### g1 (Buttons: B, F, H, I)
- **When clicked and value is 0**:  
  - Flips itself to 1.  
  - Flips adjacent cells (left, right, up, down) to the opposite value.  
  - *Example*: Clicking B (0) in H01 flips B to 1, and neighbors C and E to 0.  
- **When clicked and value is 1**:  
  - Flips itself to 0.  
  - Flips adjacent cells to the opposite value.  
  - *Example*: Clicking B (1) in H07 flips B to 1, and neighbor E to 0.  

### g2 (Buttons: D, E, G)
- **When clicked and value is 0**:  
  - Flips itself to 1.  
  - Flips adjacent cells (left, right, up, down) to the opposite value.  
  - *Example*: Clicking D (0) in H04 flips D to 0 (contradiction; unresolved).  
- **When clicked and value is 1**:  
  - Flips itself to 0.  
  - Flips adjacent cells to the opposite value.  
  - *Example*: Clicking D (1) in H02 flips D to 0 and neighbor A to 0.  

### g3 (Buttons: A, C, G, H, I)
- **When clicked**:  
  - Flips itself to the opposite value, regardless of current state.  
  - *Example*: Clicking H (0) in H03 flips H to 1. Clicking H (1) in H13 flips H to 0.  

---

## Application Procedure

1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's current value** (0 or 1) before the click.  
3. **Apply the glyph-specific rule**:  
   - For **g1/g2**: Flip the cell and its adjacent cells (left, right, up, down) to the opposite value.  
   - For **g3**: Flip the cell to the opposite value.  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip boundaries** (no changes for out-of-grid neighbors).  

---

## Uncertainties

- **g2 inconsistencies**: Some examples (e.g., H04) show no neighbor changes when clicking g2, conflicting with other cases.  
- **g1 exceptions**: H05 shows no neighbor flips for g1 when clicked (0), suggesting possible edge cases or unobserved patterns.  

This skill applies to all boards with the same glyph layout and transition rules. Unresolved cases may require additional observations.