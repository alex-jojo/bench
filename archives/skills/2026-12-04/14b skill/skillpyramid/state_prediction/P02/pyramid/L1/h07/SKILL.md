---
name: state-prediction-p02-h07
description: |
  Provisional Skill for Instance P02 with conditional neighbor toggle delegation
---

# Provisional Skill for Instance P02

## Glyph g1
**Observations:**  
- Clicking **H** (g1, value 0) in step 5 toggles it to 1.  
- Clicking **A** (g1, value 0) in step 6 toggles it to 1.  
- Clicking **H** (g1, value 1) in step 7 toggles it to 0.  

**Rule:**  
Clicking a **g1** cell toggles its value (0→1 or 1→0). Neighbor effects (toggle below if original value was 1) are handled by [reuse skill: glyph-state-conditional-toggle | when: g1 cell click | provides: conditional neighbor toggle].  

**Application:**  
When a **g1** cell is clicked, its state is flipped. Neighbor effects are determined by the original value (0/1) and glyph-specific rules via the shared capability.  

---

## Glyph g2
**Observations:**  
- Clicking **C** (g2, value 1) in step 1 toggles it to 0.  
- Clicking **E** (g2, value 0) in step 4 toggles it to 1.  

**Rule:**  
Clicking a **g2** cell toggles its value (0→1 or 1→0). No neighbor effects are triggered for this glyph.  

**Application:**  
When a **g2** cell is clicked, its state is flipped. Neighbor effects are not applied (per glyph-specific rules).  

---

## Glyph g3
**Observations:**  
- Clicking **I** (g3, value 0) in step 2 toggles it to 1.  
- Clicking **B** (g3, value 1) in step 3 toggles it to 0.  

**Rule:**  
Clicking a **g3** cell toggles its value (0→1 or 1→0). Neighbor effects (toggle right if original value was 1) are handled by [reuse skill: glyph-state-conditional-toggle | when: g3 cell click | provides: conditional neighbor toggle].  

**Application:**  
When a **g3** cell is clicked, its state is flipped. Neighbor effects are determined by the original value (0/1) and glyph-specific rules via the shared capability.  

---

## Summary and Uncertainties  
- **Core behavior:** All glyphs toggle their own state on click, with g1/g3 having conditional neighbor effects (g1 toggles below, g3 toggles right) when original value was 1.  
- **Delegation:** Neighbor effect logic is now implemented via [reuse skill: glyph-state-conditional-toggle | when: glyph-specific click | provides: conditional neighbor toggle].  
- **Unresolved cases:** Observed trajectory did not show neighbor effects, but rules are preserved as per problem statement.  

**Trajectory Reference:** H07 (steps 1–7).
