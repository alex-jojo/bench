---
name: state-prediction-p02-h02
description: |
  Provisional Skill for Instance P02
---

# Provisional Skill for Instance P02

## Glyph g1
**Evidence:**  
- **Trajectory H02, Step 1:** Clicking F (g1, value 0) toggled it to 1. No other cells changed.  
- **Trajectory H02, Step 2:** Clicking A (g1, value 0) toggled it to 1. No other cells changed.  

**Rule:**  
Delegates to [reuse skill: glyph-state-conditional-toggle | when: glyph-specific toggle | provides: conditional neighbor effects] for g1.  
**Unresolved:** Effects of clicking a **g1** cell with value **1** are untested.  

---

## Glyph g3
**Evidence:**  
- **Trajectory H02, Step 3:** Clicking G (g3, value 1) toggled it to **0** and its right neighbor (H) from **1** to **0**.  

**Rule:**  
Delegates to [reuse skill: glyph-state-conditional-toggle | when: glyph-specific toggle | provides: conditional neighbor effects] for g3.  
**Unresolved:** Effects of clicking a **g3** cell with value **0** are untested.  

---

## Glyph g2
**Evidence:**  
- **Trajectory H02, Step 4:** Clicking D (g2, value 1) toggled it to **0**. No other cells changed.  

**Rule:**  
Delegates to [reuse skill: glyph-state-conditional-toggle | when: glyph-specific toggle | provides: conditional neighbor effects] for g2.  
**Unresolved:** Effects of clicking a **g2** cell with value **0** are untested.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check its value** (0 or 1) before the click using the original board state.  
3. **Delegate to [reuse skill: glyph-state-conditional-toggle | when: glyph-specific toggle | provides: conditional neighbor effects]**  
4. **Update the board** with all changes applied simultaneously.  

**Note:** Rules are based on observed transitions. Unobserved cases (e.g., clicking a 1 for g1/g3 or 0 for g2/g3) remain unresolved. The shared capability handles known conditional neighbor effects for g1 (toggle below on 1), g3 (toggle right on 1), and g2 (no neighbors).
