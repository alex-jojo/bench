---
name: state-prediction-p03-h03
description: |
  Skill for Instance P03 with reused toggle operation
---

# Skill for Instance P03

## Glyph Rules

### g1 (Buttons: B, H, I)
**Rule:** Clicking a g1 cell toggles its value.  
**Evidence:**  
- Clicking B (initially 0) changed it to 1 (step 1).  
- Clicking H (initially 0) would toggle to 1 if clicked.  
- Clicking I (initially 1) would toggle to 0 if clicked.  
**Application:** [reuse skill: toggle-cell | when: clicking g1 cell | provides: toggle cell value]

### g2 (Buttons: A, C, F, G)
**Rule:** Clicking a g2 cell toggles its value.  
**Evidence:**  
- Clicking A (initially 1) changed it to 0 (step 8).  
- Clicking C (initially 0) would toggle to 1 if clicked.  
- Clicking F (initially 0) changed it to 1 (step 3).  
- Clicking G (initially 0) would toggle to 1 if clicked.  
**Application:** [reuse skill: toggle-cell | when: clicking g2 cell | provides: toggle cell value]

### g3 (Buttons: D, E, G)
**Rule:** Clicking a g3 cell toggles its value.  
**Evidence:**  
- Clicking D (initially 1) changed it to 0 (step 2).  
- Clicking D (initially 0) changed it to 1 (step 5).  
- Clicking E (initially 1) changed it to 0 (step 4).  
**Application:** [reuse skill: toggle-cell | when: clicking g3 cell | provides: toggle cell value]

## Unresolved Cases
- **Neighbor Effects:** The rules do not account for neighbor interactions, as no observed changes in neighbors were recorded in the trajectory. This could indicate either no neighbor effects or unobserved changes.  
- **Boundary Conditions:** The rules assume cells are toggled regardless of position, but untested cases (e.g., corner cells) may behave differently.  

## Application Procedure
1. Identify the glyph of the clicked cell.  
2. [reuse skill: toggle-cell | when: clicking any cell | provides: toggle cell value]  
3. Leave all other cells unchanged.  

**Note:** This skill assumes all glyphs follow the same toggle rule. Further testing is needed to confirm neighbor-dependent rules.
