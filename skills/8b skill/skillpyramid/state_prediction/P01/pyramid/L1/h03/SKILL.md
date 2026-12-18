---
name: state-prediction-p01-h03
description: |
  Skill for P01 with reused toggle operation
---

# Skill for P01

## Glyph g1
[reuse skill: toggle-clicked-cell | when: clicked cell with glyph g1 is 0 | provides: flip value]
**Evidence**:  
- Clicking A (g1, 0) flipped it to 1.  
- No data for g1 when clicked and it is 1.  

**Application**:  
- If a g1 button is 0, flip it using the base toggle operation.  
- If it is 1, no action.  

---

## Glyph g2
[reuse skill: toggle-clicked-cell | when: clicked cell with glyph g2 is 0 | provides: flip value]
**Evidence**:  
- Clicking E (g2, 0) flipped it to 1.  
- No data for g2 when clicked and it is 1.  

**Application**:  
- If a g2 button is 0, flip it using the base toggle operation.  
- If it is 1, no action.  

---

## Glyph g3
[reuse skill: toggle-clicked-cell | when: clicked cell with glyph g3 is 0 | provides: flip value]
**Evidence**:  
- Clicking D (g3, 1) flipped itself to 0 (no left neighbor).  
- Clicking C (g3, 1) flipped itself and the left neighbor (B) to 0.  
- No data for g3 when clicked and it is 0.  

**Application**:  
- If a g3 button is 0, flip it using the base toggle operation.  
- If it is 1, apply glyph-specific neighbor rules (e.g., left neighbor toggle).  

---

## Unresolved Cases
- **g1/g2 when clicked and 1**: No observed transitions to infer rules.  
- **g3 when clicked and 0**: No observed transitions to infer rules.  
- **Boundary conditions for g3**: Only tested left neighbor; other neighbors (e.g., right, up, down) not evaluated.  

**Note**: Rules apply simultaneously using the original board state. Chained clicks and boundary clipping are enforced.
