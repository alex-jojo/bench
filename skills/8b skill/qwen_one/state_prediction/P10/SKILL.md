

# Reusable Skill for Board Transitions

## Glyph Transition Rules

### **g1 (Buttons: B, H)**
- **Rule**: Clicking a g1 cell **flips** the cell itself.  
  - **Effect**: The clicked cell toggles between 0 and 1.  
  - **Neighbor Interaction**: No effect on neighbors.  
  - **Evidence**:  
    - H02: Clicking H (g1, 1→0), B (g1, 0→1), and other steps show only the clicked cell changes.  
    - H03: Clicking H (g1, 0→1) affects only itself.  
    - H06: Clicking B (g1, 0→1) and other steps show no neighbor changes.  

### **g2 (Buttons: E, F, G)**
- **Rule**: Clicking a g2 cell **flips** the cell itself.  
  - **Effect**: The clicked cell toggles between 0 and 1.  
  - **Neighbor Interaction**: No effect on neighbors.  
  - **Evidence**:  
    - H06: Clicking F (g2, 1→0) changes only itself.  
    - H02: Clicking E (g2, 1→0) in later steps shows no neighbor changes.  
    - H14: Clicking E (g2, 0→1) affects only itself.  

### **g3 (Buttons: A, C, I)**
- **Rule**: Clicking a g3 cell **flips** the cell itself.  
  - **Effect**: The clicked cell toggles between 0 and 1.  
  - **Neighbor Interaction**: No effect on neighbors.  
  - **Evidence**:  
    - H01: Clicking I (g3, 1→0) changes only itself.  
    - H13: Clicking I (g3, 1→0) and other steps show no neighbor changes.  
    - H20: Clicking I (g3, 0→1) affects only itself.  

## Application Procedure

1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Flip the Cell**: Toggle the clicked cell's value (0→1 or 1→0).  
3. **No Neighbor Changes**: Ensure no other cells are modified, as per the observed rules.  
4. **Simultaneous Update**: Apply changes to the board using the original state before the click.  

## Unresolved Cases

- **Neighbor Interaction**: No examples show neighbor changes, so rules for neighbor-dependent effects remain unconfirmed.  
- **Boundary Conditions**: The rules do not specify behavior at edges (e.g., clicking a corner cell), but observed examples suggest no special handling.  

This skill applies to all boards with the same glyph layout, assuming consistent transition rules across instances.