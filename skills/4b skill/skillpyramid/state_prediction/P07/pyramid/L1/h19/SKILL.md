---
name: state-prediction-p07-h19
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

[reuse skill: base-cell-flip | when: any glyph is clicked | provides: cell flip without neighbor changes]

**Evidence:**

1. **Clicking I (g1)**:  
   - Initial state: I = 1 → After click: I = 0 (flip).  
   - No neighbor changes (H = 1, G = 0 remain unchanged).  

2. **Clicking F (g2)**:  
   - Initial state: F = 1 → After click: F = 0 (flip).  
   - No neighbor changes (E = 0, G = 0 remain unchanged).  

3. **Clicking H (g2)**:  
   - Initial state: H = 1 → After click: H = 0 (flip).  
   - No neighbor changes (G = 0, I = 0 remain unchanged).  

4. **Clicking D (g3)**:  
   - Initial state: D = 0 → After click: D = 1 (flip).  
   - No neighbor changes (C = 0, E = 0 remain unchanged).  

5. **Clicking B (g3)**:  
   - Initial state: B = 0 → After click: B = 1 (flip).  
   - No neighbor changes (A = 0, C = 0 remain unchanged).  

6. **Clicking I (g1)**:  
   - Initial state: I = 0 → After click: I = 1 (flip).  
   - No neighbor changes (H = 0, G = 0 remain unchanged).  

7. **Clicking F (g2)**:  
   - Initial state: F = 0 → After click: F = 1 (flip).  
   - No neighbor changes (E = 0, G = 0 remain unchanged).  

**Application Procedure:**

- **For any glyph (g1, g2, g3)**:  
  - When a cell with the glyph is clicked, its value is flipped (0 ↔ 1).  
  - No neighbors are affected by the click.  
  - The rule applies regardless of the cell's original value (0 or 1).  

**Unresolved Cases:**  
- The problem mentions neighbor_table_00_01_10_11, but no evidence in the trajectory shows changes to neighbors. This suggests that the rules may not involve neighbor interactions, or the neighbor_table is not applicable in this instance.  
- The trajectory does not include cases where clicking a cell with a glyph changes neighbors, so no rules about neighbor behavior can be inferred from the given data.  

**Citation:**  
- Trajectory ID: H19.  
- Observed transitions: All clicks result in the clicked cell flipping, with no changes to neighbors.
