---
name: state-prediction-p11-h11
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with atomic toggle reuse
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**
### **Rule**
- [reuse skill: toggle-clicked-cell | when: g1 cell clicked | provides: cell toggle]
- If in column 3: Flip the cell directly below
- Else: Flip the cell to the right

### **Evidence**
- **Clicking F (g1, column 3)**: Toggled F and I  
- **Clicking G (g1, column 1)**: Toggled G and H  
- **Clicking B (g1, column 2)**: Toggled B and C  

### **Application**
- Boundary handling uses directional neighbors (below for column 3, right otherwise)

## **Glyph g2**
### **Rule**
- [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: cell toggle]
- If in row 2: Flip the cell directly below
- Else: No neighbor flips

### **Evidence**
- **Clicking E (g2, row 2)**: Toggled E and H  
- **Clicking D (g2, row 2)**: Toggled D only  
- **Clicking C (g2, row 1)**: Toggled C only  

### **Application**
- Middle row (row 2) triggers downward neighbor flip

## **Glyph g3**
### **Rule**
- [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: cell toggle]
- If in column 1: Flip the cell to the right
- Else: Flip the cell directly below

### **Evidence**
- **Clicking H (g3, column 2)**: Toggled H and I  
- **Clicking A (g3, column 1)**: Toggled A and B  
- **Clicking I (g3, column 3)**: Toggled I (unresolved boundary case)

### **Application**
- Column 1 uses right neighbor, others use downward neighbor

## **Summary**
- All glyphs delegate cell toggling to [toggle-clicked-cell]
- Additional neighbor flips follow glyph-specific directional rules
- Boundary cases require further observation for I (g3, column 3)

## Constraints / Guardrails
- Neighbor flips only occur after atomic toggle
- Must use original board state for all updates
- Glyph-specific rules override base toggle behavior
