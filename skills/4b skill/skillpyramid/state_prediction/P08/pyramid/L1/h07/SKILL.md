---
name: state-prediction-p08-h07
description: |
  Skill Output
---

### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

**Summary:**  
Clicking a cell with glyph `g1`, `g2`, or `g3` triggers the `cell-flip-atomic` operation, which flips the clicked cell's value (0 → 1 or 1 → 0) without modifying neighboring cells. This behavior is consistent across all glyphs in this instance.

---

### **Glyph g1**  
**Rule:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors** are affected.  

**Supporting Evidence:**  
- Clicking `E` (g1, value 1) → flipped to 0.  
- Clicking `B` (g1, value 0) → flipped to 1.  
- No neighbor changes observed in any step involving g1.  

**Application Procedure:**  
- [reuse skill: cell-flip-atomic | when: clicking a g1, g2, or g3 cell | provides: flipping the clicked cell's value]  
- Verify the clicked cell's value toggles (0→1 or 1→0).  

---

### **Glyph g2**  
**Rule:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors** are affected.  

**Supporting Evidence:**  
- Clicking `D` (g2, value 1) → flipped to 0.  
- Clicking `G` (g2, value 1) → flipped to 0 (implied by trajectory steps).  
- No neighbor changes observed in any step involving g2.  

**Application Procedure:**  
- [reuse skill: cell-flip-atomic | when: clicking a g1, g2, or g3 cell | provides: flipping the clicked cell's value]  
- Verify the clicked cell's value toggles (0→1 or 1→0).  

---

### **Glyph g3**  
**Rule:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors** are affected.  

**Supporting Evidence:**  
- Clicking `F` (g3, value 1) → flipped to 0.  
- Clicking `H` (g3, value 1) → flipped to 0 (implied by trajectory steps).  
- No neighbor changes observed in any step involving g3.  

**Application Procedure:**  
- [reuse skill: cell-flip-atomic | when: clicking a g1, g2, or g3 cell | provides: flipping the clicked cell's value]  
- Verify the clicked cell's value toggles (0→1 or 1→0).  

---

### **Unresolved Cases**  
- The rules for all glyphs are identical (flipping the clicked cell only). This contradicts the problem's statement that glyphs may have different effects based on the cell's value. However, the provided trajectory contains no evidence of neighbor changes, so this rule is the only one that can be definitively inferred.  
- No data exists to distinguish between different neighbor effects for glyphs. The observed behavior suggests that all glyphs behave identically in this instance.  

**Citation:**  
- Trajectory ID: `H07`  
- Observations: All clicks resulted in the clicked cell flipping, with no changes to neighbors.

---

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Ensure no changes occur to adjacent cells.  

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied.  

## Output  
- The clicked cell's value is flipped (0↔1).  
- All other cells remain unchanged.
