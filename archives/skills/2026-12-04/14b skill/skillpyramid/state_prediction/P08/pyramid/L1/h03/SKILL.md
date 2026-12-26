---
name: state-prediction-p08-h03
description: |
  Provisional Skill for Instance P08
---

# Provisional Skill for Instance P08

## Glyph g1 (Buttons B, E, I)
**Evidence**:  
- Clicking I (value 0) → toggled to 1 (Step 4).  
- Clicking I (value 1) → toggled to 0 (Step 7).  
- Clicking E (not observed in this trajectory, but inferred from symmetry with I).  

**Rule**:  
Clicking a **g1** cell triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: value inversion]. This is confirmed by the observed behavior of I in Steps 4 and 7.  

**Application**:  
When a **g1** cell is clicked, its value flips via the shared toggle operation. No neighboring cells are affected.  

---

## Glyph g2 (Buttons C, D, G)
**Evidence**:  
- Clicking G (value 1) → toggled to 0 (Step 2).  
- Clicking C (value 0) → toggled to 1 (Step 5).  
- Clicking D (value 0) → toggled to 1 (Step 6).  

**Rule**:  
Clicking a **g2** cell triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: value inversion]. This is confirmed by the observed behavior of G, C, and D.  

**Application**:  
When a **g2** cell is clicked, its value flips via the shared toggle operation. No neighboring cells are affected.  

---

## Glyph g3 (Buttons A, F, H)
**Evidence**:  
- Clicking A (value 1) → toggled to 0 (Step 3).  
- Clicking F (value 1) → toggled to 0 (Step 1).  

**Rule**:  
Clicking a **g3** cell triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: value inversion]. This is **hypothesized** based on symmetry with g1 and g2, but **untested** for 0 → 1 transitions. The observed cases only show 1 → 0.  

**Application**:  
When a **g3** cell is clicked, its value flips via the shared toggle operation. No neighboring cells are affected. **Uncertainty**: The 0 → 1 behavior for g3 is untested and remains a possibility.  

---

## Summary  
- **g1 and g2**: Confirmed toggle behavior (0 ↔ 1) on all observed clicks.  
- **g3**: Observed 1 → 0 transitions only; 0 → 1 behavior is untested.  
- **No neighboring cell changes** observed in this trajectory.  
- **Rule applicability**: Applies to any cell with the respective glyph, regardless of remaining clicks or goal state.  

**Unresolved Case**: The effect of clicking a **g3** cell with value 0 is not confirmed.
